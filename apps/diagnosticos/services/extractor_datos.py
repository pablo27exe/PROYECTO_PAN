# apps/diagnosticos/services/extractor_datos.py

import re
from typing import Dict, List, Optional, Tuple, Any
from dataclasses import dataclass, field
from decimal import Decimal, InvalidOperation

# =====================================================
# ESTRUCTURAS DE DATOS
# =====================================================

@dataclass
class ParametroClinico:
    """Representa un parámetro clínico extraído"""
    valor: float
    unidad: str
    contexto: str  # 'normal', 'alto', 'bajo', 'en_ayunas', etc.
    raw_text: str
    confianza: float = 1.0

@dataclass
class Sintoma:
    """Representa un síntoma o hallazgo"""
    termino: str
    categoria: str  # 'sintoma', 'habito', 'hallazgo', 'laboratorio'
    intensidad: Optional[str] = None  # 'leve', 'moderado', 'severo'
    raw_text: str = ""

@dataclass
class ResultadoExtraccion:
    """Resultado completo de la extracción"""
    texto_original: str
    parametros_clinicos: Dict[str, ParametroClinico] = field(default_factory=dict)
    sintomas: List[Sintoma] = field(default_factory=list)
    palabras_clave: List[str] = field(default_factory=list)
    contexto: Dict[str, Any] = field(default_factory=dict)
    errores: List[str] = field(default_factory=list)


# =====================================================
# EXTRACTOR PRINCIPAL
# =====================================================

class ExtractorDatos:
    """
    Extractor detallado de información nutricional
    
    Extrae:
    - Parámetros clínicos (glucosa, colesterol, IMC, presión arterial, etc.)
    - Síntomas y hallazgos
    - Hábitos alimenticios
    - Factores temporales (tiempo, frecuencia)
    - Palabras clave para diagnóstico
    """
    
    def __init__(self):
        self._inicializar_patrones()
        self._inicializar_diccionarios()
    
    # =====================================================
    # INICIALIZACIÓN DE PATRONES
    # =====================================================
    
    def _inicializar_patrones(self):
        """Inicializa todos los patrones regex para extracción"""
        
        # Patrones para parámetros clínicos
        self.patrones_clinicos = {
            # Parámetros metabólicos
            'glucosa': {
                'patron': r'glucosa\s*[:;]\s*(\d+(?:\.\d+)?)\s*(mg/dl|mg|dl)?',
                'unidad_defecto': 'mg/dL',
                'valores_normales': (70, 100),
                'categorias': {
                    'hipoglucemia': (0, 70),
                    'normal': (70, 100),
                    'prediabetes': (100, 126),
                    'diabetes': (126, 1000)
                }
            },
            'colesterol_total': {
                'patron': r'colesterol\s*(?:total)?\s*[:;]\s*(\d+(?:\.\d+)?)\s*(mg/dl)?',
                'unidad_defecto': 'mg/dL',
                'valores_normales': (0, 200),
                'categorias': {
                    'deseable': (0, 200),
                    'limite': (200, 240),
                    'alto': (240, 1000)
                }
            },
            'colesterol_ldl': {
                'patron': r'(?:ldl|colesterol\s+malo)\s*[:;]\s*(\d+(?:\.\d+)?)\s*(mg/dl)?',
                'unidad_defecto': 'mg/dL'
            },
            'colesterol_hdl': {
                'patron': r'(?:hdl|colesterol\s+bueno)\s*[:;]\s*(\d+(?:\.\d+)?)\s*(mg/dl)?',
                'unidad_defecto': 'mg/dL'
            },
            'trigliceridos': {
                'patron': r'triglic[eé]ridos?\s*[:;]\s*(\d+(?:\.\d+)?)\s*(mg/dl)?',
                'unidad_defecto': 'mg/dL',
                'valores_normales': (0, 150)
            },
            
            # Antropometría
            'imc': {
                'patron': r'imc\s*[:;]\s*(\d+(?:\.\d+)?)\s*(?:kg/m2)?',
                'unidad_defecto': 'kg/m²',
                'valores_normales': (18.5, 24.9),
                'categorias': {
                    'bajo_peso': (0, 18.5),
                    'normal': (18.5, 24.9),
                    'sobrepeso': (25, 29.9),
                    'obesidad_1': (30, 34.9),
                    'obesidad_2': (35, 39.9),
                    'obesidad_3': (40, 100)
                }
            },
            'peso': {
                'patron': r'peso\s*[:;]\s*(\d+(?:\.\d+)?)\s*(kg|kilos|kilogramos)?',
                'unidad_defecto': 'kg'
            },
            'talla': {
                'patron': r'(?:talla|estatura)\s*[:;]\s*(\d+(?:\.\d+)?)\s*(m|cm|metros|centimetros)?',
                'unidad_defecto': 'm'
            },
            'percentil_peso': {
                'patron': r'percentil\s*(?:de\s*)?peso\s*[:;]\s*(\d+(?:\.\d+)?)\s*(?:%|percentil)?',
                'unidad_defecto': '%'
            },
            
            # Presión arterial
            'presion_sistolica': {
                'patron': r'presi[oó]n\s*(?:arterial\s*)?sist[oó]lica\s*[:;]\s*(\d+)',
                'unidad_defecto': 'mmHg'
            },
            'presion_diastolica': {
                'patron': r'presi[oó]n\s*(?:arterial\s*)?diast[oó]lica\s*[:;]\s*(\d+)',
                'unidad_defecto': 'mmHg'
            },
            
            # Estadios de enfermedad renal
            'filtrado_glomerular': {
                'patron': r'(?:fg|filtrado\s+glomerular|tasa\s+de\s+filtraci[oó]n)\s*[:;]\s*(\d+(?:\.\d+)?)\s*(ml/min)?',
                'unidad_defecto': 'mL/min'
            },
            'creatinina': {
                'patron': r'creatinina\s*[:;]\s*(\d+(?:\.\d+)?)\s*(mg/dl)?',
                'unidad_defecto': 'mg/dL'
            },
            
            # Hemoglobina
            'hemoglobina': {
                'patron': r'hemoglobina\s*[:;]\s*(\d+(?:\.\d+)?)\s*(g/dl|g/dL)?',
                'unidad_defecto': 'g/dL'
            },
            'hemoglobina_glicosilada': {
                'patron': r'(?:hba1c|hemoglobina\s+glicosilada)\s*[:;]\s*(\d+(?:\.\d+)?)\s*(?:%|porciento)?',
                'unidad_defecto': '%'
            },
            
        }
        
        # Patrones para contexto/clasificación
        self.patrones_contexto = {
            'temporal': {
                'en_ayunas': r'\b(?:en\s+ayunas|ayunas)\b',
                'postprandial': r'\b(?:despu[eé]s\s+de\s+comer|postprandial|posprandial)\b',
                'en_la_mañana': r'\b(?:mañana|a.m|am)\b',
                'en_la_tarde': r'\b(?:tarde|p.m|pm)\b',
                'reciente': r'\b(?:reciente|actual|ahora|hoy)\b',
                'cronico': r'\b(?:cr[oó]nico|siempre|desde\s+hace)\b',
            },
            'cambio': {
                'aumento': r'\b(?:aumento|incremento|subi[oó]|mayor|elevado|más\s+alto)\b',
                'disminucion': r'\b(?:disminuci[oó]n|baj[oó]|menor|descenso|reducci[oó]n)\b',
                'pérdida': r'\b(?:p[eé]rdida|perdi[oó]|baj[oó]\s+de\s+peso)\b',
                'ganancia': r'\b(?:ganancia|aument[oó]|subi[oó]\s+de\s+peso)\b',
            },
            'frecuencia': {
                'siempre': r'\b(?:siempre|todo\s+el\s+tiempo|constantemente)\b',
                'frecuente': r'\b(?:frecuente|a\s+menudo|habitualmente|seguido)\b',
                'ocasional': r'\b(?:ocasional|a\s+veces|de\s+vez\s+en\s+cuando)\b',
                'nunca': r'\b(?:nunca|jam[aá]s|no\s+nunca)\b',
            }
        }
    
    def _inicializar_diccionarios(self):
        """Inicializa diccionarios de términos médicos y nutricionales"""
        
        # Síntomas comunes - VERSIÓN AMPLIADA
        self.sintomas_nutricionales = {
            'gastrointestinales': [
                'náusea', 'vómito', 'diarrea', 'estreñimiento', 'gastritis',
                'acidez', 'reflujo', 'distensión', 'saciedad', 'inapetencia',
                'apetito', 'hambre', 'sed', 'polidipsia', 'polifagia',
                # NUEVOS TÉRMINOS
                'dispepsia', 'flatulencia', 'meteorismo', 'pirosis', 'eructos',
                'regurgitación', 'disfagia', 'odinofagia', 'esteatorrea',
                'heces pastosas', 'heces liquidas', 'heces duras', 'tenesmo'
            ],
            'sistemicos': [
                'cansancio', 'fatiga', 'debilidad', 'astenia', 'adínamia',
                'fiebre', 'escalofríos', 'sudoración', 'insomnio', 'somnolencia',
                # NUEVOS TÉRMINOS
                'letargo', 'malestar general', 'hipotermia', 'hipertermia',
                'escalofríos', 'diaforesis', 'hipersomnia', 'parálisis', 'parestesia'
            ],
            'nutricionales': [
                'desnutrición', 'obesidad', 'sobrepeso', 'bajo peso',
                'edema', 'ascitis', 'caquexia', 'sarcopenia',
                # NUEVOS TÉRMINOS
                'emaciación', 'marasmo', 'kwashiorkor', 'pérdida de masa muscular',
                'pérdida de masa grasa', 'flacidez', 'palidez', 'xerosis',
                'queilitis', 'glositis', 'petequias', 'equimosis', 'acantosis nigricans'
            ],
            'conductuales': [
                'ansiedad', 'depresión', 'estrés', 'trastorno conducta alimentaria',
                'atracones', 'restricción', 'purga', 'vómito inducido',
                # NUEVOS TÉRMINOS
                'bulimia', 'anorexia nerviosa', 'vigorexia', 'ortorexia',
                'comer emocional', 'comer nocturno', 'compulsión alimentaria',
                'selectividad alimentaria', 'neofobia alimentaria', 'pica'
            ],
            # NUEVA CATEGORÍA: Metabólicos
            'metabolicos': [
                'hiperglucemia', 'hipoglucemia', 'hiperinsulinemia', 'resistencia insulina',
                'hipercolesterolemia', 'hipertrigliceridemia', 'hiperuricemia', 'gota',
                'hipercalcemia', 'hipocalcemia', 'hiperkalemia', 'hipokalemia',
                'hipernatremia', 'hiponatremia', 'hipermagnesemia', 'hipomagnesemia'
            ],
            # NUEVA CATEGORÍA: Signos físicos
            'signos_fisicos': [
                'palidez', 'ictericia', 'cianosis', 'xerosis', 'folículos hiperqueratósicos',
                'hemorragia petequial', 'equimosis', 'edema maleolar', 'ascitis',
                'hepatomegalia', 'esplenomegalia', 'caquexia', 'emaciación'
            ]
        }
        
        # Palabras clave para diagnóstico - VERSIÓN AMPLIADA
        self.palabras_clave_diagnostico = {
            # Metabólicas
            'diabetes': [
                'diabetes', 'azúcar alta', 'hiperglucemia', 'hipoglucemia',
                'glucosa elevada', 'glucosa alta', 'azúcar en sangre',
                # NUEVOS TÉRMINOS
                'diabetes tipo 1', 'diabetes tipo 2', 'diabetes gestacional',
                'prediabetes', 'resistencia insulina', 'hba1c elevada',
                'hemoglobina glicosilada alta', 'cetosis', 'cetoacidosis'
            ],
            'dislipidemia': [
                'colesterol alto', 'triglicéridos alto', 'grasas alta',
                'colesterol elevado', 'triglicéridos elevados', 'hdl bajo', 'ldl alto',
                # NUEVOS TÉRMINOS
                'hipercolesterolemia', 'hipertrigliceridemia', 'dislipidemia mixta',
                'colesterol total elevado', 'lipidos elevados'
            ],
            'hipertension': [
                'presión alta', 'hipertensión', 'tensión alta',
                'presión arterial elevada', 'hta', 'crisis hipertensiva'
            ],
            'anemia': [
                'anemia', 'hierro bajo', 'ferritina baja', 'hemoglobina baja',
                'hematíes bajos', 'ferropenia', 'anemia ferropénica',
                'anemia megaloblástica', 'vitamina b12 baja', 'folato bajo'
            ],
            'osteoporosis': [
                'osteoporosis', 'calcio bajo', 'vitamina d baja',
                'densidad ósea baja', 'fragilidad ósea', 'riesgo fractura',
                'osteopenia', 'desmineralización ósea', 'raquitismo', 'osteomalacia'
            ],
            # NUEVAS CATEGORÍAS
            'obesidad': [
                'obesidad', 'sobrepeso', 'imc alto', 'exceso de peso',
                'obesidad mórbida', 'obesidad severa', 'obesidad clase 1',
                'obesidad clase 2', 'obesidad clase 3', 'obesidad androide',
                'obesidad ginoide', 'obesidad visceral', 'obesidad sarcopénica'
            ],
            'desnutricion': [
                'desnutrición', 'bajo peso', 'imc bajo', 'pérdida de peso',
                'desnutrición proteica', 'desnutrición calórica', 'marasmo',
                'kwashiorkor', 'emaciación', 'caquexia', 'pérdida masa muscular',
                'pérdida masa grasa', 'desgaste', 'consumción'
            ],
            'trastorno_conducta': [
                'anorexia', 'bulimia', 'atracones', 'restricción', 'purga',
                'vómito inducido', 'trastorno alimentario', 'tca',
                'comer emocional', 'comer compulsivo', 'binging', 'purging',
                'vigorexia', 'ortorexia', 'selectividad alimentaria'
            ],
            'malabsorcion': [
                'malabsorción', 'esteatorrea', 'diarrea crónica', 'perdida nutrientes',
                'mala absorción', 'síndrome malabsortivo', 'intolerancia alimentaria',
                'enfermedad celiaca', 'intolerancia lactosa', 'sobrecrecimiento bacteriano'
            ],
            'deshidratacion': [
                'deshidratación', 'deshidratado', 'falta de agua', 'pérdida líquidos',
                'sed intensa', 'sequedad', 'oliguria', 'hipovolemia', 'deshidratación severa'
            ],
            'hepatopatia': [
                'hígado graso', 'esteatosis hepática', 'nash', 'hepatopatía',
                'hígado graso no alcohólico', 'enfermedad hepática', 'cirrosis',
                'esteatohepatitis', 'hígado graso metabólico'
            ],
            'nefropatia': [
                'enfermedad renal', 'insuficiencia renal', 'nefropatía',
                'filtrado glomerular bajo', 'creatinina elevada', 'uremia',
                'proteinuria', 'albuminuria'
            ]
        }
    
    # =====================================================
    # MÉTODOS PRINCIPALES
    # =====================================================
    
    def extraer(self, texto: str) -> ResultadoExtraccion:
        """
        Extrae toda la información del texto ingresado por el nutriólogo
        
        Args:
            texto: Texto escrito por el nutriólogo
            
        Returns:
            ResultadoExtraccion con toda la información estructurada
        """
        resultado = ResultadoExtraccion(texto_original=texto)
        texto_normalizado = self._normalizar_texto(texto)
        
        # 1. Extraer parámetros clínicos
        resultado.parametros_clinicos = self._extraer_parametros(texto_normalizado)
        
        # 2. Extraer síntomas
        resultado.sintomas = self._extraer_sintomas(texto_normalizado)
        
        # 3. Extraer palabras clave
        resultado.palabras_clave = self._extraer_palabras_clave(texto_normalizado)
        
        # 4. Extraer contexto
        resultado.contexto = self._extraer_contexto(texto_normalizado)
        
        return resultado
    
    def _normalizar_texto(self, texto: str) -> str:
        """Normaliza el texto para mejor extracción"""
        texto = texto.lower()
        # Reemplazar caracteres especiales
        texto = re.sub(r'[áä]', 'a', texto)
        texto = re.sub(r'[éë]', 'e', texto)
        texto = re.sub(r'[íï]', 'i', texto)
        texto = re.sub(r'[óö]', 'o', texto)
        texto = re.sub(r'[úü]', 'u', texto)
        # Eliminar puntuación redundante
        texto = re.sub(r'[;,.]', ' ', texto)
        return texto
    
    # =====================================================
    # EXTRACCIÓN DE PARÁMETROS CLÍNICOS
    # =====================================================
    
    def _extraer_parametros(self, texto: str) -> Dict[str, ParametroClinico]:
        """Extrae todos los parámetros clínicos del texto"""
        parametros = {}
        
        for nombre, config in self.patrones_clinicos.items():
            resultado = self._buscar_parametro(texto, nombre, config)
            if resultado:
                parametros[nombre] = resultado
        
        return parametros
    
    def _buscar_parametro(self, texto: str, nombre: str, config: dict) -> Optional[ParametroClinico]:
        """Busca un parámetro específico en el texto"""
        patron = config['patron']
        match = re.search(patron, texto)
        
        if not match:
            return None
        
        try:
            valor = float(match.group(1))
        except (ValueError, TypeError, InvalidOperation):
            return None
        
        unidad = (match.group(2) if match.lastindex and match.lastindex >= 2 else None) or config.get('unidad_defecto', '')
        if not unidad:
            unidad = config.get('unidad_defecto', '')
        
        # Determinar contexto (normal, alto, bajo)
        contexto = self._clasificar_parametro(valor, config)
        
        return ParametroClinico(
            valor=valor,
            unidad=unidad,
            contexto=contexto,
            raw_text=match.group(0),
            confianza=1.0
        )
    
    def _clasificar_parametro(self, valor: float, config: dict) -> str:
        """Clasifica el valor del parámetro según rangos predefinidos"""
        categorias = config.get('categorias', {})
        if not categorias:
            return 'no_clasificado'
        
        for categoria, (min_val, max_val) in categorias.items():
            if min_val <= valor < max_val:
                return categoria
        
        return 'fuera_de_rango'
    
    # =====================================================
    # EXTRACCIÓN DE SÍNTOMAS
    # =====================================================
    
    def _extraer_sintomas(self, texto: str) -> List[Sintoma]:
        """Extrae síntomas del texto"""
        sintomas_encontrados = []
        
        for categoria, terminos in self.sintomas_nutricionales.items():
            for termino in terminos:
                if re.search(rf'\b{termino}\b', texto):
                    # Detectar intensidad
                    intensidad = self._detectar_intensidad(texto, termino)
                    
                    sintomas_encontrados.append(Sintoma(
                        termino=termino,
                        categoria=categoria,
                        intensidad=intensidad,
                        raw_text=termino
                    ))
        
        return sintomas_encontrados
    
    def _detectar_intensidad(self, texto: str, termino: str) -> Optional[str]:
        """Detecta la intensidad de un síntoma en el contexto"""
        patrones_intensidad = {
            'severo': r'\b(?:muy|severo|intenso|excesivo|extremo|grave)\b',
            'moderado': r'\b(?:moderado|regular|algo)\b',
            'leve': r'\b(?:leve|poco|ligero|suave)\b'
        }
        
        # Buscar intensidad cerca del término
        for intensidad, patron in patrones_intensidad.items():
            # Buscar intensidad antes del término
            if re.search(rf'{patron}\s+{termino}', texto):
                return intensidad
            # Buscar intensidad después del término
            if re.search(rf'{termino}\s+{patron}', texto):
                return intensidad
        
        return None
    
    # =====================================================
    # EXTRACCIÓN DE PALABRAS CLAVE
    # =====================================================
    
    def _extraer_palabras_clave(self, texto: str) -> List[str]:
        """Extrae palabras clave para diagnóstico"""
        palabras = set()
        
        # Palabras del diccionario de diagnóstico
        for categoria, terminos in self.palabras_clave_diagnostico.items():
            for termino in terminos:
                if re.search(rf'\b{termino}\b', texto):
                    palabras.add(termino)
                    palabras.add(categoria)
        
        # Palabras de los patrones clínicos (nombres)
        for nombre in self.patrones_clinicos.keys():
            if nombre in texto:
                palabras.add(nombre)
        
        return list(palabras)
    
    # =====================================================
    # EXTRACCIÓN DE CONTEXTO
    # =====================================================
    
    def _extraer_contexto(self, texto: str) -> Dict[str, Any]:
        """Extrae información contextual del texto"""
        contexto = {
            'temporal': [],
            'cambio': [],
            'frecuencia': [],
            'sospechas': []
        }
        
        # Buscar patrones de contexto
        for tipo, subpatrones in self.patrones_contexto.items():
            for nombre, patron in subpatrones.items():
                if re.search(patron, texto):
                    contexto[tipo].append(nombre)
        
        return contexto
    
    # =====================================================
    # MÉTODOS DE UTILIDAD
    # =====================================================
    
    def resumen_extraccion(self, resultado: ResultadoExtraccion) -> str:
        """Genera un resumen legible de la extracción"""
        lineas = ["=" * 50, "RESUMEN DE EXTRACCIÓN", "=" * 50]
        
        # Parámetros clínicos
        if resultado.parametros_clinicos:
            lineas.append("\nPARÁMETROS CLÍNICOS:")
            for nombre, param in resultado.parametros_clinicos.items():
                lineas.append(f"  • {nombre}: {param.valor} {param.unidad} ({param.contexto})")
        
        # Síntomas
        if resultado.sintomas:
            lineas.append("\nSÍNTOMAS DETECTADOS:")
            for s in resultado.sintomas:
                intensidad = f" [{s.intensidad}]" if s.intensidad else ""
                lineas.append(f"  • {s.termino} ({s.categoria}){intensidad}")
        
        # Palabras clave
        if resultado.palabras_clave:
            lineas.append("\nPALABRAS CLAVE:")
            lineas.append(f"  {', '.join(resultado.palabras_clave)}")
        
        # Contexto
        if any(resultado.contexto.values()):
            lineas.append("\nCONTEXTO:")
            if resultado.contexto.get('temporal'):
                lineas.append(f"  • Temporal: {', '.join(resultado.contexto['temporal'])}")
            if resultado.contexto.get('cambio'):
                lineas.append(f"  • Cambio: {', '.join(resultado.contexto['cambio'])}")
            if resultado.contexto.get('frecuencia'):
                lineas.append(f"  • Frecuencia: {', '.join(resultado.contexto['frecuencia'])}")
        
        return "\n".join(lineas)


# =====================================================
# FUNCIÓN DE AYUDA RÁPIDA
# =====================================================

def extraer_datos(texto: str) -> ResultadoExtraccion:
    """Función rápida para extraer datos de un texto"""
    extractor = ExtractorDatos()
    return extractor.extraer(texto)

# EJEMPLO DE USO

if __name__ == "__main__":
    extractor = ExtractorDatos()
    
    # Texto de ejemplo
    texto_prueba = """
    Paciente con glucosa: 145 mg/dL, colesterol total 220 mg/dl.
    Presenta mucha sed y cansancio constante. También refiere aumento de peso.
    IMC: 31.5, presión sistólica 130.
    """
    
    resultado = extractor.extraer(texto_prueba)
    print(extractor.resumen_extraccion(resultado))