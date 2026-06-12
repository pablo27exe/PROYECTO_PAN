# apps/diagnosticos/services/red_neuronal.py

import os
import re
import pickle
import numpy as np
from typing import Optional, List, Tuple, Dict
from django.conf import settings

# =====================================================
# RUTAS DE MODELOS
# =====================================================

ML_DIR           = os.path.join(settings.BASE_DIR, 'apps', 'diagnosticos', 'ml_models')
RUTA_MODELO      = os.path.join(ML_DIR, 'red_neuronal.pkl')
RUTA_VECTORIZER  = os.path.join(ML_DIR, 'vectorizer.pkl')
RUTA_ENCODER     = os.path.join(ML_DIR, 'label_encoder.pkl')
RUTA_METRICAS    = os.path.join(ML_DIR, 'metricas.pkl')

UMBRAL_RED = 0.40


# =====================================================
# PREPROCESAMIENTO
# =====================================================

def preprocesar_texto(texto: str) -> str:
    """
    Normaliza el texto antes de vectorizarlo.
    Aplicado tanto al entrenar como al predecir para garantizar consistencia.
    """
    texto = texto.lower()
    for a, b in [('á','a'),('é','e'),('í','i'),('ó','o'),('ú','u'),
                 ('ä','a'),('ë','e'),('ï','i'),('ö','o'),('ü','u')]:
        texto = texto.replace(a, b)
    texto = re.sub(r'[^\w\s]', ' ', texto)
    texto = re.sub(r'\s+', ' ', texto).strip()
    return texto


def aumentar_datos(textos: List[str], etiquetas: List[str], factor: int = 2) -> Tuple[List[str], List[str]]:
    """
    Genera variaciones de los textos originales para aumentar el dataset.
    """
    import random
    random.seed(42)

    sinonimos = {
        'inadecuada':   ['insuficiente', 'deficiente', 'suboptima', 'baja'],
        'excesiva':     ['elevada', 'alta', 'aumentada', 'sobreingesta'],
        'incrementado': ['aumentado', 'elevado', 'mayor', 'alto'],
        'disminuido':   ['reducido', 'bajo', 'menor', 'deficit'],
        'paciente':     ['persona', 'individuo', 'adulto'],
        'consumo':      ['ingesta', 'ingestion', 'aporte'],
        'dieta':        ['alimentacion', 'habitos alimentarios', 'regimen'],
        'insuficiente': ['inadecuado', 'bajo', 'deficiente', 'suboptimo'],
        'exceso':       ['sobreconsumo', 'cantidad excesiva', 'demasiado'],
        'requerimiento': ['necesidad', 'meta', 'objetivo nutricional'],
    }

    textos_aug = list(textos)
    etiquetas_aug = list(etiquetas)

    for texto, etiqueta in zip(textos, etiquetas):
        tokens = texto.split()
        stopwords_suaves = {'el','la','los','las','un','una','por','con','de','del'}
        tokens_sin_stop = [t for t in tokens if t not in stopwords_suaves]
        
        # Técnica 1: eliminar una palabra no esencial
        if len(tokens_sin_stop) > 3:
            idx = random.randint(0, len(tokens_sin_stop) - 1)
            variacion = ' '.join(tokens_sin_stop[:idx] + tokens_sin_stop[idx+1:])
            textos_aug.append(variacion)
            etiquetas_aug.append(etiqueta)

        # Técnica 2: reemplazar con sinónimo
        for palabra, opciones in sinonimos.items():
            if palabra in texto:
                reemplazo = random.choice(opciones)
                variacion = texto.replace(palabra, reemplazo, 1)
                textos_aug.append(variacion)
                etiquetas_aug.append(etiqueta)
                break

    return textos_aug, etiquetas_aug


# =====================================================
# CLASE PRINCIPAL
# =====================================================

class RedNeuronal:
    """
    Clasificador MLP que complementa al motor de reglas.
    """

    def __init__(self):
        self.modelo      = None
        self.vectorizer  = None
        self.encoder     = None
        self.entrenado   = False
        self.metricas    = {}

        self._frases_ambiguas = self._cargar_frases_ambiguas()

        os.makedirs(ML_DIR, exist_ok=True)
        self.cargar_modelo()

    # ─────────────────────────────────────────────────────
    # 1. DETECCIÓN DE FRASES AMBIGUAS
    # ─────────────────────────────────────────────────────

    def _cargar_frases_ambiguas(self) -> set:
        try:
            from ..models import TerminoDescarte, Tema, Subtema, Caso

            vocab_pan = set()
            for tema in Tema.objects.filter(activo=True):
                if tema.palabras_clave:
                    vocab_pan.update(p.lower() for p in tema.palabras_clave)
            for subtema in Subtema.objects.filter(activo=True):
                if subtema.palabras_clave:
                    vocab_pan.update(p.lower() for p in subtema.palabras_clave)
            for caso in Caso.objects.filter(activo=True):
                if caso.palabras_clave:
                    vocab_pan.update(p.lower() for p in caso.palabras_clave)

            terminos_descarte = set(
                TerminoDescarte.objects.values_list('termino', flat=True)
            )
            ambiguos = {t.lower() for t in terminos_descarte if t.lower() in vocab_pan}
            print(f"[RedNeuronal] Términos ambiguos detectados: {ambiguos}")
            return ambiguos

        except Exception:
            return {'gasto', 'restriccion', 'perdida', 'deficit'}

    def es_texto_ambiguo(self, texto: str) -> Tuple[bool, List[str]]:
        tokens = set(preprocesar_texto(texto).split())
        encontrados = [t for t in self._frases_ambiguas if t in tokens]
        return bool(encontrados), encontrados

    # ─────────────────────────────────────────────────────
    # 2. AUMENTO DE DATOS (INTERNO)
    # ─────────────────────────────────────────────────────

    def _aumentar_datos(self, textos: List[str], etiquetas: List[str], factor: int = 2) -> Tuple[List[str], List[str]]:
        return aumentar_datos(textos, etiquetas, factor)

    # ─────────────────────────────────────────────────────
    # 3. ENTRENAMIENTO
    # ─────────────────────────────────────────────────────

    def entrenar(self, textos: List[str], etiquetas: List[str], 
                usar_aumento: bool = True, validacion_cruzada: bool = True) -> Dict:
        """
        Entrena el modelo desde cero con los datos proporcionados.
        """
        from sklearn.neural_network import MLPClassifier
        from sklearn.feature_extraction.text import TfidfVectorizer
        from sklearn.preprocessing import LabelEncoder
        from sklearn.model_selection import train_test_split
        from sklearn.metrics import f1_score, accuracy_score
        import warnings
        
        if len(textos) < 5:
            return {
                'exito': False,
                'error': f'Se necesitan al menos 5 ejemplos para entrenar. Se tienen {len(textos)}.'
            }
        
        # Preprocesar textos
        textos_proc = [preprocesar_texto(t) for t in textos]
        
        # Aumento de datos (opcional)
        ejemplos_orig = len(textos)
        if usar_aumento and len(textos) < 200:
            textos_proc, etiquetas = self._aumentar_datos(textos_proc, etiquetas)
            print(f"[RedNeuronal] Dataset aumentado: {ejemplos_orig} → {len(textos_proc)} ejemplos")
        
        # Vectorizar con TF-IDF
        self.vectorizer = TfidfVectorizer(
            max_features=500,
            ngram_range=(1, 2),
            min_df=1
        )
        X = self.vectorizer.fit_transform(textos_proc)
        
        # Codificar etiquetas
        self.encoder = LabelEncoder()
        y = self.encoder.fit_transform(etiquetas)
        
        # Dividir en train/test (manejando clases con pocos ejemplos)
        # Verificar si todas las clases tienen al menos 2 ejemplos para stratify
        from collections import Counter
        conteo_clases = Counter(y)
        clases_validas = all(count >= 2 for count in conteo_clases.values())
        
        if len(textos_proc) >= 20 and len(set(etiquetas)) > 1 and clases_validas:
            try:
                X_train, X_test, y_train, y_test = train_test_split(
                    X, y, test_size=0.15, random_state=42, stratify=y
                )
            except ValueError:
                # Si falla stratify, usar sin stratify
                X_train, X_test, y_train, y_test = train_test_split(
                    X, y, test_size=0.15, random_state=42
                )
        else:
            # Si hay clases con un solo ejemplo, usar todo para entrenamiento
            X_train, X_test, y_train, y_test = X, X, y, y
            print("[RedNeuronal] Advertencia: Clases con pocos ejemplos, omitiendo validación")
        
        # Crear y entrenar modelo
        self.modelo = MLPClassifier(
            hidden_layer_sizes=(128, 64, 32),  #capas
            activation='relu',
            solver='adam',
            alpha=0.0001,  # Menor regularización
            batch_size=16,  # Batch más pequeño
            learning_rate='adaptive',
            max_iter=1000,  # Más iteraciones
            early_stopping=True,
            validation_fraction=0.1,
            random_state=42,
            verbose=True  # Para ver el progreso
        )
        
        with warnings.catch_warnings():
            warnings.filterwarnings("ignore", category=UserWarning)
            self.modelo.fit(X_train, y_train)
        
        # Métricas básicas
        y_pred = self.modelo.predict(X_test)
        metricas = {
            'exito': True,
            'ejemplos_orig': ejemplos_orig,
            'ejemplos_total': len(textos_proc),
            'clases': list(self.encoder.classes_),
            'accuracy': round(float(accuracy_score(y_test, y_pred)), 4),
            'f1_macro': round(float(f1_score(y_test, y_pred, average='macro', zero_division=0)), 4),
            'f1_weighted': round(float(f1_score(y_test, y_pred, average='weighted', zero_division=0)), 4),
        }
        
        # Validación cruzada
        if validacion_cruzada and len(textos_proc) >= 20 and len(set(etiquetas)) >= 2:
            metricas['validacion_cruzada'] = self._validacion_cruzada(X, y, n_folds=5)
        
        self.entrenado = True
        self.metricas = metricas
        self.guardar_modelo()
        print(f"[RedNeuronal] Entrenamiento completado: accuracy={metricas['accuracy']}, f1_macro={metricas['f1_macro']}")
        return metricas

    # ─────────────────────────────────────────────────────
    # 4. VALIDACIÓN CRUZADA
    # ─────────────────────────────────────────────────────

    def _validacion_cruzada(self, X, y, n_folds=5):
        from sklearn.model_selection import StratifiedKFold
        from sklearn.metrics import f1_score, accuracy_score
        from sklearn.neural_network import MLPClassifier
        import warnings
        import numpy as np
        
        skf = StratifiedKFold(n_splits=n_folds, shuffle=True, random_state=42)
        f1_scores = []
        acc_scores = []
        f1_train_scores = []
        
        with warnings.catch_warnings():
            warnings.filterwarnings("ignore")
            
            for train_idx, test_idx in skf.split(X, y):
                X_train, X_test = X[train_idx], X[test_idx]
                y_train, y_test = y[train_idx], y[test_idx]
                
                modelo = MLPClassifier(
                    hidden_layer_sizes=(64, 32),
                    activation='relu',
                    alpha=0.001,
                    max_iter=200,
                    random_state=42,
                    early_stopping=True,
                    validation_fraction=0.1,
                    verbose=False
                )
                
                modelo.fit(X_train, y_train)
                y_pred = modelo.predict(X_test)
                y_pred_train = modelo.predict(X_train)
                
                f1_scores.append(f1_score(y_test, y_pred, average='macro', zero_division=0))
                acc_scores.append(accuracy_score(y_test, y_pred))
                f1_train_scores.append(f1_score(y_train, y_pred_train, average='macro', zero_division=0))
        
        sobreajuste = np.mean(f1_train_scores) - np.mean(f1_scores) > 0.15
        
        return {
            'n_folds': n_folds,
            'f1_macro_mean': round(np.mean(f1_scores), 4),
            'f1_macro_std': round(np.std(f1_scores), 4),
            'accuracy_mean': round(np.mean(acc_scores), 4),
            'f1_train_mean': round(np.mean(f1_train_scores), 4),
            'sobreajuste': sobreajuste,
            'alerta': 'Posible sobreajuste detectado' if sobreajuste else None
        }

    # ─────────────────────────────────────────────────────
    # 5. PREDICCIÓN
    # ─────────────────────────────────────────────────────

    def predecir(self, texto: str) -> Optional[Dict]:
        if not self.entrenado or self.modelo is None:
            return None

        hay_ambiguedad, terminos = self.es_texto_ambiguo(texto)
        if hay_ambiguedad:
            print(f"[RedNeuronal] Texto ambiguo ({terminos}), delegando a flujo de ambigüedad")
            return {
                'ambiguo': True,
                'terminos_ambiguos': terminos,
                'fuente': 'red_neuronal'
            }

        texto_proc = preprocesar_texto(texto)

        try:
            X = self.vectorizer.transform([texto_proc])
            probas = self.modelo.predict_proba(X)[0]

            idx_mejor = int(np.argmax(probas))
            confianza = float(probas[idx_mejor])
            clave = self.encoder.inverse_transform([idx_mejor])[0]

            if confianza < UMBRAL_RED:
                print(f"[RedNeuronal] '{clave}' descartado (confianza {confianza:.2f} < {UMBRAL_RED})")
                return None

            return {
                'clave': clave,
                'confianza': round(confianza, 4),
                'confianza_ui': self._mapear_confianza_ui(confianza),
                'fuente': 'red_neuronal',
                'ambiguo': False
            }

        except Exception as e:
            print(f"[RedNeuronal] Error en predicción: {e}")
            return None

    # ─────────────────────────────────────────────────────
    # 6. APRENDIZAJE INCREMENTAL
    # ─────────────────────────────────────────────────────

    def aprender(self, texto: str, clave_diagnostico: str) -> bool:
        self._guardar_ejemplo_bd(texto, clave_diagnostico)
        ejemplos_nuevos = self._contar_ejemplos_pendientes()
        print(f"[RedNeuronal] Ejemplo guardado. Pendientes: {ejemplos_nuevos}")
        return True

    # ─────────────────────────────────────────────────────
    # 7. PERSISTENCIA
    # ─────────────────────────────────────────────────────

    def guardar_modelo(self) -> bool:
        try:
            with open(RUTA_MODELO, 'wb') as f: pickle.dump(self.modelo, f)
            with open(RUTA_VECTORIZER, 'wb') as f: pickle.dump(self.vectorizer, f)
            with open(RUTA_ENCODER, 'wb') as f: pickle.dump(self.encoder, f)
            with open(RUTA_METRICAS, 'wb') as f: pickle.dump(self.metricas, f)
            print(f"[RedNeuronal] Modelo guardado en {ML_DIR}")
            return True
        except Exception as e:
            print(f"[RedNeuronal] Error al guardar: {e}")
            return False

    def cargar_modelo(self) -> bool:
        try:
            rutas = [RUTA_MODELO, RUTA_VECTORIZER, RUTA_ENCODER]
            if all(os.path.exists(r) for r in rutas):
                with open(RUTA_MODELO, 'rb') as f: self.modelo = pickle.load(f)
                with open(RUTA_VECTORIZER, 'rb') as f: self.vectorizer = pickle.load(f)
                with open(RUTA_ENCODER, 'rb') as f: self.encoder = pickle.load(f)
                if os.path.exists(RUTA_METRICAS):
                    with open(RUTA_METRICAS, 'rb') as f: self.metricas = pickle.load(f)
                self.entrenado = True
                print(f"[RedNeuronal] Modelo cargado — {len(self.encoder.classes_)} clases, {len(self.vectorizer.vocabulary_)} términos")
                return True
        except Exception as e:
            print(f"[RedNeuronal] No se pudo cargar: {e}")
        return False

    # ─────────────────────────────────────────────────────
    # 8. MÉTODOS INTERNOS
    # ─────────────────────────────────────────────────────

    def _guardar_ejemplo_bd(self, texto: str, clave_diagnostico: str):
        from ..models import PalabraClaveAprendida, Caso
        try:
            caso = Caso.objects.filter(clave=clave_diagnostico).first()
            tokens = preprocesar_texto(texto).split()

            for token in tokens:
                if len(token) < 4:
                    continue
                obj, created = PalabraClaveAprendida.objects.get_or_create(
                    caso=caso,
                    termino=token,
                    defaults={'confianza': 0.50, 'fuente': 'neuronal', 'veces_confirmada': 1}
                )
                if not created:
                    obj.veces_confirmada += 1
                    obj.confianza = min(0.99, float(obj.confianza) + 0.05)
                    obj.save()
        except Exception as e:
            print(f"[RedNeuronal] Error guardando en BD: {e}")

    def _contar_ejemplos_pendientes(self) -> int:
        from ..models import PalabraClaveAprendida
        return PalabraClaveAprendida.objects.filter(fuente='neuronal').count()

    def _mapear_confianza_ui(self, confianza: float) -> int:
        if confianza <= 0: return 0
        if confianza >= 1: return 100
        if confianza < 0.40: return int((confianza / 0.40) * 40)
        if confianza < 0.70: return int(40 + ((confianza - 0.40) / 0.30) * 35)
        return int(75 + ((confianza - 0.70) / 0.30) * 25)