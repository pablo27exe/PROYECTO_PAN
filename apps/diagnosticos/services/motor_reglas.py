# apps/diagnosticos/services/motor_reglas.py

from typing import List, Dict, Any, Optional
from ..models import Tema, Subtema, Caso, Subcaso, Punto, PalabraClaveAprendida

class MotorReglas:
    """
    Motor de inferencias para diagnóstico nutricional.

    Flujo principal:
        1. Verificar si el texto contiene términos de descarte
           - Si el término solo está en descarte → rechazar inmediatamente
           - Si el término está en descarte Y en el diccionario PAN → advertir ambigüedad
        2. Si pasa el filtro, evaluar coincidencias en los niveles jerárquicos:
           tema → subtema → caso (→ subcaso/punto si existen)
        3. Consolidar resultados priorizando el nivel más específico encontrado
        4. Calcular puntuación combinando precisión y cobertura + bonus de título
    """

    def __init__(self):
        # Cargar pesos desde BD (o usar defaults calibrados si no hay registro)
        self.pesos = self._cargar_pesos()

        # Construir vocabulario completo del diccionario PAN para detección de ambigüedad
        # Se hace una sola vez al instanciar el motor para no repetir queries
        self.vocabulario_pan = self._construir_vocabulario_pan()

        # Clasificar términos de descarte en: solo_descarte vs ambiguos
        self.terminos_descarte, self.terminos_ambiguos = self._clasificar_terminos_descarte()

    # =========================================================
    # INICIALIZACIÓN
    # =========================================================

    def _cargar_pesos(self) -> Dict[str, float]:

            from ..models import PesosHeuristica
            pesos_activos = PesosHeuristica.objects.filter(activo=True).first()
            if pesos_activos:
                return {
                    'tema':    float(pesos_activos.peso_tema),
                    'subtema': float(pesos_activos.peso_subtema),
                    'caso':    float(pesos_activos.peso_caso),
                    'subcaso': float(pesos_activos.peso_subcaso),
                    'punto':   float(pesos_activos.peso_punto),
                    'umbral':  float(pesos_activos.umbral_minimo)
                }
            #umbral 0.10 para mayor sensibilidad
            return {
                'tema': 0.10, 'subtema': 0.20, 'caso': 0.40,
                'subcaso': 0.15, 'punto': 0.15,
                'umbral': 0.10
            }

    def _construir_vocabulario_pan(self) -> set:
        """
        Construye un conjunto con TODAS las palabras clave del diccionario PAN
        (temas, subtemas y casos).
        
        Se usa para detectar ambigüedad: si una palabra de descarte también
        aparece aquí, no debe descartarse automáticamente sino advertir al usuario.
        """
        vocabulario = set()

        for tema in Tema.objects.filter(activo=True):
            vocabulario.update(p.lower() for p in tema.palabras_clave)

        for subtema in Subtema.objects.filter(activo=True):
            vocabulario.update(p.lower() for p in subtema.palabras_clave)

        for caso in Caso.objects.filter(activo=True):
            vocabulario.update(p.lower() for p in caso.palabras_clave)

        return vocabulario

    def _clasificar_terminos_descarte(self):

        from ..models import TerminoDescarte
        todos = list(TerminoDescarte.objects.values_list('termino', flat=True))

        solo_descarte = set()
        ambiguos = set()

        for termino in todos:
            t = termino.lower()
            if t in self.vocabulario_pan:
                ambiguos.add(t)
            else:
                solo_descarte.add(t)

        return solo_descarte, ambiguos

    # =========================================================
    # MÉTODO PRINCIPAL
    # =========================================================

    def diagnosticar(
    self,
    palabras: List[str],
    ignorar_ambiguedad: bool = False,
    umbral_override: float = None
) -> List[Dict]:
        """
        umbral_override permite bajar el umbral temporalmente cuando
        se llama desde una confirmación de ambigüedad. Esto es secundario —
        la solución principal es reutilizar diagnosticos_tentativos desde
        hibrido.py, pero este override sirve como fallback.
        """
        texto = " ".join(p.lower() for p in palabras)

        if not ignorar_ambiguedad:
            resultado_descarte = self._verificar_descarte(texto)
            if resultado_descarte['tipo'] == 'descarte_inmediato':
                return [resultado_descarte['payload']]
            if resultado_descarte['tipo'] == 'ambiguo':
                diagnosticos_tentativos = self._evaluar_todos_los_niveles(texto)
                resultado_descarte['payload']['diagnosticos_tentativos'] = diagnosticos_tentativos[:3]
                return [resultado_descarte['payload']]
        else:
            resultado_descarte = self._verificar_descarte(texto)
            if resultado_descarte['tipo'] == 'descarte_inmediato':
                return [resultado_descarte['payload']]

        # Aplicar umbral override si se especificó
        umbral_original = self.pesos['umbral']
        if umbral_override is not None:
            self.pesos['umbral'] = umbral_override
            print(f"[Motor] Umbral ajustado temporalmente: {umbral_original} → {umbral_override}")

        try:
            resultados = self._evaluar_todos_los_niveles(texto)
            for r in resultados:
                r['palabras_encontradas'] = self._encontrar_palabras_coincidentes(
                    texto, r.get('palabras_clave', [])
                )
            return resultados[:4]
        finally:
            # Restaurar umbral original siempre, incluso si hay excepción
            self.pesos['umbral'] = umbral_original

    # =========================================================
    # VERIFICACIÓN DE DESCARTE
    # =========================================================

    def _verificar_descarte(self, texto: str) -> Dict:
        """
        Evalúa el texto contra los dos conjuntos de términos de descarte.

        Retorna un dict con 'tipo' que puede ser:
            'ninguno'          → el texto pasa limpio
            'descarte_inmediato' → contiene término que solo está en descarte
            'ambiguo'          → contiene término que está en descarte Y en PAN
        
        La prioridad es: si hay descarte inmediato, no importa si también
        hay ambigüedad — se descarta de una vez.
        """
        from ..models import TerminoDescarte, FactorDescarte
        palabras_texto = texto.split()

        # Buscar términos de descarte inmediato
        for termino in self.terminos_descarte:
            if termino in palabras_texto:
                # Obtener justificación desde BD
                td = TerminoDescarte.objects.filter(
                    termino__iexact=termino
                ).select_related('factor').first()
                justificacion = td.factor.justificacion if td else 'Factor no nutricional detectado'

                return {
                    'tipo': 'descarte_inmediato',
                    'payload': {
                        'descartado': True,
                        'termino': termino,
                        'justificacion': justificacion
                    }
                }

        # Buscar términos ambiguos
        ambiguos_encontrados = [t for t in self.terminos_ambiguos if t in palabras_texto]
        if ambiguos_encontrados:
            return {
                'tipo': 'ambiguo',
                'payload': {
                    'ambiguo': True,
                    'terminos_ambiguos': ambiguos_encontrados,
                    'mensaje': (
                        f"Se detectaron términos con doble contexto: "
                        f"{', '.join(ambiguos_encontrados)}. "
                        f"¿La consulta es de contexto nutricional o no nutricional?"
                    )
                }
            }

        return {'tipo': 'ninguno', 'payload': None}

    # =========================================================
    # EVALUACIÓN POR NIVELES
    # =========================================================

    def _evaluar_todos_los_niveles(self, texto: str) -> List[Dict]:
        """
        Evalúa temas, subtemas y casos, luego consolida priorizando
        el nivel más específico con puntuación suficiente.
        """
        resultados_casos    = self._evaluar_casos(texto)
        resultados_subtemas = self._evaluar_subtemas(texto)
        resultados_temas    = self._evaluar_temas(texto)

        return self._consolidar_resultados(
            resultados_casos, resultados_subtemas, resultados_temas
        )

    def _evaluar_temas(self, texto: str) -> List[Dict]:
        """
        Evalúa el nivel 1 (temas).
        Se usa como fallback cuando no hay suficiente información
        para llegar a subtema o caso.
        """
        resultados = []

        for tema in Tema.objects.filter(activo=True):
            puntuacion, detalle = self._calcular_puntuacion(
                texto,
                tema.palabras_clave,
                tema.titulo,
                getattr(tema, 'descripcion', '')
            )

            if puntuacion >= self.pesos['umbral']:
                resultados.append({
                    'nivel': 'tema',
                    'id': tema.id,
                    'clave': tema.clave,
                    'titulo': tema.titulo,
                    'puntuacion': puntuacion,
                    'palabras_clave': tema.palabras_clave,
                    'detalle': detalle
                })

        return sorted(resultados, key=lambda x: x['puntuacion'], reverse=True)

    def _evaluar_subtemas(self, texto: str) -> List[Dict]:
        """
        Evalúa el nivel 2 (subtemas).
        
        Incluye puntuación del tema padre con su peso correspondiente,
        y aplica bonus si el texto coincide con el título o descripción
        del subtema.
        """
        resultados = []

        for subtema in Subtema.objects.filter(activo=True).select_related('tema'):
            # Puntuación propia del subtema
            pct_subtema, detalle_subtema = self._calcular_puntuacion(
                texto,
                subtema.palabras_clave,
                subtema.titulo,
                getattr(subtema, 'descripcion', '')
            )

            # Puntuación del tema padre (contexto jerárquico)
            pct_tema, _ = self._calcular_puntuacion(
                texto,
                subtema.tema.palabras_clave,
                subtema.tema.titulo,
                ''
            )

            # Puntuación ponderada por nivel
            # El subtema tiene el mayor peso aquí porque es el nivel que se evalúa
            puntuacion = (
                pct_subtema * self.pesos['subtema'] +
                pct_tema    * self.pesos['tema']
            )

            # Normalizar al rango 0-1 considerando solo los pesos usados
            peso_total_usado = self.pesos['subtema'] + self.pesos['tema']
            puntuacion_normalizada = puntuacion / peso_total_usado if peso_total_usado else 0

            if puntuacion_normalizada >= self.pesos['umbral']:
                resultados.append({
                    'nivel': 'subtema',
                    'id': subtema.id,
                    'clave': subtema.clave,
                    'titulo': subtema.titulo,
                    'puntuacion': round(puntuacion_normalizada, 4),
                    'palabras_clave': subtema.palabras_clave,
                    'tema_clave': subtema.tema.clave,
                    'tema_titulo': subtema.tema.titulo,
                    'detalle': {
                        **detalle_subtema,
                        'pct_tema': round(pct_tema, 4),
                        'coincidencias_subtema': detalle_subtema.get('coincidencias', 0),
                        'total_subtema': detalle_subtema.get('total_palabras', 0),
                    }
                })

        return sorted(resultados, key=lambda x: x['puntuacion'], reverse=True)

    def _evaluar_casos(self, texto: str) -> List[Dict]:

        resultados = []

        for caso in Caso.objects.filter(activo=True).select_related('subtema__tema'):
            # Puntuación del caso
            pct_caso, detalle_caso = self._calcular_puntuacion(
                texto,
                caso.palabras_clave,
                caso.titulo,
                ''
            )

            # Puntuación del subtema padre
            pct_subtema, _ = self._calcular_puntuacion(
                texto,
                caso.subtema.palabras_clave,
                caso.subtema.titulo,
                ''
            )

            # Puntuación del tema abuelo
            pct_tema, _ = self._calcular_puntuacion(
                texto,
                caso.subtema.tema.palabras_clave,
                caso.subtema.tema.titulo,
                ''
            )

            # Puntuación ponderada usando los tres niveles
            puntuacion = (
                pct_caso    * self.pesos['caso'] +
                pct_subtema * self.pesos['subtema'] +
                pct_tema    * self.pesos['tema']
            )

            # Normalizar al rango 0-1
            peso_total_usado = self.pesos['caso'] + self.pesos['subtema'] + self.pesos['tema']
            puntuacion_normalizada = puntuacion / peso_total_usado if peso_total_usado else 0

            if puntuacion_normalizada >= self.pesos['umbral']:
                resultados.append({
                    'nivel': 'caso',
                    'id': caso.id,
                    'clave': caso.clave,
                    'titulo': caso.titulo,
                    'puntuacion': round(puntuacion_normalizada, 4),
                    'palabras_clave': caso.palabras_clave,
                    'subtema_clave': caso.subtema.clave,
                    'subtema_titulo': caso.subtema.titulo,
                    'tema_clave': caso.subtema.tema.clave,
                    'tema_titulo': caso.subtema.tema.titulo,
                    'detalle': {
                        **detalle_caso,
                        'pct_subtema': round(pct_subtema, 4),
                        'pct_tema': round(pct_tema, 4),
                        'coincidencias_caso': detalle_caso.get('coincidencias', 0),
                        'total_caso': detalle_caso.get('total_palabras', 0),
                    }
                })

        return sorted(resultados, key=lambda x: x['puntuacion'], reverse=True)

    # =========================================================
    # CÁLCULO DE PUNTUACIÓN
    # =========================================================

    def _calcular_puntuacion(
        self,
        texto: str,
        palabras_clave: list,
        titulo: str = '',
        descripcion: str = ''
    ) -> tuple:
        """
        Calcula la puntuación de coincidencia entre el texto y un nivel del PAN.

        Combina tres métricas:

        1. PRECISIÓN: ¿cuántas palabras del texto están en las palabras clave?
           → Mide qué tan relevante es el texto para este nivel.
           → Favorece textos cortos y precisos como títulos exactos.
           
           precision = palabras_del_texto_que_están_en_clave / total_palabras_texto

        2. COBERTURA: ¿cuántas palabras clave están en el texto?
           → Mide qué tan completa es la coincidencia con el nivel.
           → Favorece textos largos con mucha terminología.
           
           cobertura = palabras_clave_encontradas_en_texto / total_palabras_clave

        3. BONUS DE TÍTULO: ¿cuántas palabras del título del nivel están en el texto?
           → Detecta cuando el nutriólogo escribe directamente el nombre del diagnóstico.
           → Si el título completo está en el texto → puntuación máxima (1.0).
           
        Puntuación final = precision * 0.45 + cobertura * 0.35 + bonus_titulo * 0.20

        Los pesos internos (0.45, 0.35, 0.20) son fijos porque representan la
        importancia relativa de cada métrica dentro del cálculo de un solo nivel.
        Son distintos a los pesos de PesosHeuristica, que ponderan los niveles
        entre sí (tema vs subtema vs caso).
        """
        if not palabras_clave:
            return 0.0, {}

        palabras_clave_lower = [p.lower() for p in palabras_clave]
        # Tokenizar el texto en palabras individuales de 3+ caracteres
        tokens_texto = set(t for t in texto.split() if len(t) >= 3)

        # --- PRECISIÓN ---
        # De todas las palabras del texto, ¿cuántas están en palabras_clave?
        tokens_en_clave = sum(
            1 for t in tokens_texto
            if t in palabras_clave_lower
        )
        precision = tokens_en_clave / len(tokens_texto) if tokens_texto else 0

        # --- COBERTURA ---
        # De todas las palabras_clave, ¿cuántas están en el texto?
        clave_en_texto = sum(
            1 for p in palabras_clave_lower
            if p in tokens_texto
        )
        cobertura = clave_en_texto / len(palabras_clave_lower)

        # --- BONUS DE TÍTULO ---
        bonus_titulo = self._calcular_bonus_titulo(texto, titulo)

        # --- BONUS DE DESCRIPCIÓN (peso menor) ---
        # Útil cuando el nutriólogo parafrasea la descripción oficial
        bonus_descripcion = self._calcular_bonus_titulo(texto, descripcion) if descripcion else 0

        # --- PUNTUACIÓN COMBINADA ---
        # Si el título coincide exactamente (bonus_titulo == 1.0),
        # la puntuación final será al menos 0.20, suficiente para superar el umbral.
        # Si además hay buena precisión y cobertura, puede llegar a 1.0.
        puntuacion = (
            precision        * 0.45 +
            cobertura        * 0.35 +
            bonus_titulo     * 0.15 +
            bonus_descripcion * 0.05
        )

        detalle = {
            'precision':          round(precision, 4),
            'cobertura':          round(cobertura, 4),
            'bonus_titulo':       round(bonus_titulo, 4),
            'bonus_descripcion':  round(bonus_descripcion, 4),
            'coincidencias':      clave_en_texto,
            'total_palabras':     len(palabras_clave_lower),
            'tokens_evaluados':   len(tokens_texto),
        }

        return round(puntuacion, 4), detalle

    def _calcular_bonus_titulo(self, texto: str, titulo: str) -> float:
        """
        Calcula qué proporción de las palabras significativas del título
        están presentes en el texto.

        Ignora palabras de menos de 4 caracteres (artículos, preposiciones).

        Casos especiales:
        - Si el título completo (normalizado) está contenido en el texto → 1.0
        - Si todas las palabras significativas están → 1.0
        - Si ninguna → 0.0
        - Si parcialmente → proporción de las que sí están
        """
        if not titulo:
            return 0.0

        # Normalizar ambos textos
        titulo_norm = titulo.lower()
        for a, b in [('á','a'),('é','e'),('í','i'),('ó','o'),('ú','u')]:
            titulo_norm = titulo_norm.replace(a, b)

        # Caso exacto: el título completo está en el texto
        if titulo_norm in texto:
            return 1.0

        # Caso parcial: contar palabras significativas del título que están en el texto
        palabras_titulo = [
            p for p in titulo_norm.split()
            if len(p) >= 4  # ignorar artículos y preposiciones cortas
        ]

        if not palabras_titulo:
            return 0.0

        encontradas = sum(1 for p in palabras_titulo if p in texto)
        return encontradas / len(palabras_titulo)

    # =========================================================
    # CONSOLIDACIÓN DE RESULTADOS
    # =========================================================

    def _consolidar_resultados(
        self,
        casos: List[Dict],
        subtemas: List[Dict],
        temas: List[Dict]
    ) -> List[Dict]:
        """
        Decide qué resultados mostrar según la jerarquía de especificidad.

        Reglas:
        1. Si hay casos con buena puntuación → mostrar casos.
           Adjuntar el subtema y tema al que pertenecen como contexto.
        
        2. Si no hay casos suficientes pero hay subtemas →
           mostrar el subtema e indicar que se necesita más información
           para llegar al caso específico.
        
        3. Si solo hay temas → mostrar tema como contexto general
           y pedir descripción más detallada.
        
        4. Si hay casos pero su puntuación es baja y hay subtemas con
           puntuación alta → preferir el subtema (más confiable que un
           caso con coincidencia forzada).
        
        El umbral de "buena puntuación" para casos se fija en
        umbral * 1.5 para exigir más certeza antes de descender al nivel 3.
        """
        UMBRAL_CASO = self.pesos['umbral'] * 1.5

        # Caso 1: hay casos con puntuación suficiente
        if casos and casos[0]['puntuacion'] >= UMBRAL_CASO:
            # Adjuntar contexto jerárquico a cada caso
            for c in casos:
                c['contexto_jerarquico'] = {
                    'subtema_clave': c.get('subtema_clave', ''),
                    'subtema_titulo': c.get('subtema_titulo', ''),
                    'tema_clave': c.get('tema_clave', ''),
                    'tema_titulo': c.get('tema_titulo', ''),
                }
            return casos

        # Caso 2: hay subtemas pero no casos suficientemente buenos
        if subtemas:
            mejor_subtema = subtemas[0]
            # Indicar que se necesita más detalle para bajar al caso
            mejor_subtema['requiere_detalle'] = not bool(
                casos and casos[0]['puntuacion'] >= self.pesos['umbral']
            )
            mejor_subtema['mensaje_detalle'] = (
                f"Se identificó el subtema {mejor_subtema['clave']} — "
                f"{mejor_subtema['titulo']}. "
                f"Proporciona más información para determinar el caso específico."
            ) if mejor_subtema['requiere_detalle'] else None

            # Adjuntar casos relacionados aunque no superen el umbral alto
            casos_relacionados = [
                c for c in casos
                if c.get('subtema_clave') == mejor_subtema['clave']
            ]
            mejor_subtema['casos_relacionados'] = casos_relacionados[:3]

            return subtemas

        # Caso 3: solo hay temas
        if temas:
            for t in temas:
                t['requiere_detalle'] = True
                t['mensaje_detalle'] = (
                    f"Se identificó el tema {t['clave']} — {t['titulo']}. "
                    f"Describe síntomas, hábitos o parámetros específicos para continuar."
                )
            return temas

        # Caso 4: nada superó el umbral — devolver los mejores aunque sean bajos
        todos = sorted(casos + subtemas + temas, key=lambda x: x['puntuacion'], reverse=True)
        return todos[:2] if todos else []

    # =========================================================
    # UTILIDADES
    # =========================================================

    def _encontrar_palabras_coincidentes(self, texto: str, palabras_clave: list) -> List[str]:
        """Devuelve las palabras clave que efectivamente aparecieron en el texto."""
        return [p for p in palabras_clave if p.lower() in texto]

    def _mapear_puntuacion_ui(self, puntuacion: float) -> int:
        """
        Mapea la puntuación interna (0.0 - 1.0) a un porcentaje
        legible para el nutriólogo (0 - 100%).

        Se aplica una escala no lineal para que:
        - Puntuaciones bajas (ruido) no aparezcan como "20% de confianza"
          cuando en realidad son coincidencias débiles.
        - Puntuaciones altas reflejen mejor la certeza real del motor.

        Escala:
            0.00 - 0.15  →  0  - 20%   (por debajo del umbral, resultado débil)
            0.15 - 0.40  →  20 - 50%   (coincidencia parcial)
            0.40 - 0.70  →  50 - 80%   (coincidencia buena)
            0.70 - 1.00  →  80 - 100%  (coincidencia alta o título exacto)
        """
        if puntuacion <= 0:
            return 0
        if puntuacion >= 1:
            return 100

        if puntuacion < 0.10:
            return int((puntuacion / 0.10) * 30)
        elif puntuacion < 0.25:
            return int(30 + ((puntuacion - 0.10) / 0.15) * 30)
        elif puntuacion < 0.50:
            return int(60 + ((puntuacion - 0.25) / 0.25) * 25)
        else:
            return int(85 + ((puntuacion - 0.50) / 0.50) * 15)