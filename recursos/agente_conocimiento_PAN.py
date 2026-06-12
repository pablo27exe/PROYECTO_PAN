#DISEÑO DE UN AGENTE BASADO EN CONOCIMIENTO PARA EL PROCESO DE ATENCIoN NUTRICIONAL ENFOCADO AL PROCESO PES
#ID22028 PABLO MUNGUIA ROMERO V.1.0 

#BASE DE CONOCIMIENTO (LISTADO DE TERMINOLOGiA DE DIAGNOSTICO NUTRICIONAL)
#Esta parte incluye unicamente a los problemas de ingestion pero para define la estructura de la base de conocimiento
#Se espera más adelante el diseño completo desarrollado en PostgreSQL

#Diccionario de restricciones de descarte
Factores = {
    "economicas":
    {
        
        "terminos" : ["costo","recurso","accesible","gasto","limitacion","alcance","precio","presupuesto","barato","asequible","economico","inversion"],
        "accion": "Descarte",
        "justificacion" : "No se consideran factores economicos"
    },
    "psicologicas":
    {
        
        "terminos" : ["psicologico","miedo","culpa","emocion","sentiemientos","conducta","transtorno","ansiedad","estres","felicidad","tristeza","motivacion","confianza","preocupacion","satisfaccion","frustacion","mental","cognitivo","percepecion","personalidad","comportamiento","gusto","depresion"],
        "accion": "Descarte",
        "justificacion" : "No se consideran factores psicologicos"
    }
}

#Diccionario de Terminologia
PAN = [
    {
        "tipo": "tema",
        "clave": "NI",
        "titulo": "ingestion",
        "descripcion": "Problemas actuales relacionados con la ingestion de energia, nutrimentos, liquidos o sustancias bioactivas que se obtienen mediante una dieta via oral o a través de apoyo nutricional",  
        "palabras_clave": ["problemas","consumo","dieta","alimentos","nutrientes","carbohidratos","grasas","lipidos","proteinas","energia","calorias","fibra","exceso","deficiencia","agua","ingestion", "sustancias bioactivas", "dieta", "via oral", "apoyo nutricional","vitaminas","minerales","desnutricion","deshidratacion","insuficiente","aumento", "perdida","peso","no intencional","sobrealimentacion","periodo","inanicion","sobrepeso","obesidad","desequilibrio","gasto","paciente","nutrcion","desequilibrio","alteracion","severo","masa","muscular","musculo","ingesta","ingestion","proceso","deficit","energetico","incremento","disminucion","interaccion","condicion"],
        "contenido":[

            {
                "tipo": "subtema",
                "clave": "NI-1",
                "titulo": "Balance energético",
                "descripcion": "Cambios reales o estimados en el balance energético (calorias/kcal/kJ)",
                "palabras_clave" : ["cambios","reales","balance", "energetico", "calorias", "kcal", "kJ", "gasto","get","total","reposo","tasa","consumo","ingesta","proteica","estado","positivo","negativo","ganancia","peso","perdida","deficit","equilibrio","restriccion","requerimiento","aumento","actividad","fisica","horario","comida","irregular","porciones","pequeñas","grandes","abundates","elevado","alimentos","ultraprocesados","frecuente", "alimento","alta","densidad","calorica"],
                "contenido": [
                    {
                        "tipo": "caso",
                        "clave": "NI-1.1",
                        "titulo": "Gasto energético incrementado",
                        "palabras_clave": ["gasto", "energetico", "incrementado","aumento","actividad","fisica"],
                    },
                    
                    {
                        "tipo": "caso",
                        "clave": "NI-1.2",
                        "titulo": "Ingestion energética inadecuada (suboptima)",
                        "palabras_clave": ["Ingestion", "energetica", "inadecuada","suboptima","horario","comida","irregular","porciones","pequeñas"],
                    },
                    
                    {
                        "tipo": "caso",
                        "clave": "NI-1.3",
                        "titulo": "Ingestion energetica excesiva",
                        "palabras_clave": ["gasto", "energetico", "incrementado","consumo","elevado","alimentos", "ultraprocesados"],
                    },
                    
                    {
                        "tipo": "caso",
                        "clave": "NI-1.4",
                        "titulo": "Prediccion de ingestion energética inadecuada (suboptima)",
                        "palabras_clave": ["prediccion", "ingestion", "energetica", "inadecuada", "suboptima"],
                    },
                    
                    {
                        "tipo": "caso",
                        "clave": "NI-1.5",
                        "titulo": "Prediccion de ingestion energética excesiva",
                        "palabras_clave": ["prediccion", "ingestion", "energetica", "excesiva","consumo","elevado","alimentos","alta","densidad","calorica"],
                    }
                ]
            },
            
 
            {
                "tipo": "subtema",
                "clave": "NI-2",
                "titulo": "Ingestion via oral o apoyo nutricio (2)",
                "descripcion" : "Ingestion actual o estimada de alimentos o bebidas mediante una dieta via oral o a través de apoyo nutricio, comparada con las metas del paciente/cliente",
                "palabras_clave" : ["ingestion", "actual", "estimada", "alimento", "bebidas", "mediante", "dieta", "via", "oral", "través", "apoyo", "nutricio", "comparada", "metas", "paciente", "cliente", "requerido","consumido","medicion","ingesta","alimentaria","estimar","soporte","nutricional","composicion","alimentos","adherencia","adecuacion","administracion","infusion","parenteral","enteral","deficit","exceso","necesidades","apoyo","inadecuado","excesiva"],
                "contenido":[
                    {
                        "tipo": "caso",
                        "clave": "NI-2.1",
                        "titulo": "Ingestion via oral inadecuada (suboptima) ",
                        "palabras_clave": ["Ingestion","via","oral","Inadecuada", "suboptima"],
                    },
                    {
                        "tipo": "caso",
                        "clave": "NI-2.2",
                        "titulo": "Ingestion via oral excesiva",
                        "palabras_clave": ["Ingestion", "via", "oral", "excesiva"],
                    },
                    {
                        "tipo": "caso",
                        "clave": "NI-2.3",
                        "titulo": "Infusion inadecuada (suboptima) de nutricion enteral",
                        "palabras_clave": ["Infusion", "inadecuada", "suboptima", "nutricion", "enteral"],
                    },
                    {
                        "tipo": "caso",
                        "clave": "NI-2.4",
                        "titulo": " Infusion excesiva de nutricion enteral",
                        "palabras_clave": ["Infusion", "excesiva", "nutricion", "enteral"],
                    },
                    {
                        "tipo": "caso",
                        "clave": "NI-2.5",
                        "titulo": "Composicion de nutricion enteral no acorde con los requerimientos",
                        "palabras_clave": ["Composicion", "nutricion", "enteral", "acorde", "requerimientos"],
                    },
                    {
                        "tipo": "caso",
                        "clave": "NI-2.6",
                        "titulo": "Administracion de nutricion enteral no acorde con los requerimientos",
                        "palabras_clave": ["Administracion", "nutricion", "enteral", "acorde", "requerimientos"],
                    },
                    {
                        "tipo": "caso",
                        "clave": "NI-2.7",
                        "titulo": "Infusion inadecuada (suboptima) de nutricion parenteral",
                        "palabras_clave": ["Infusion", "inadecuada", "suboptima", "nutricion", "parenteral"],
                    },
                    {
                        "tipo": "caso",
                        "clave": "NI-2.8",
                        "titulo": "Infusion excesiva de nutricion parenteral",
                        "palabras_clave": ["Infusion", "excesiva", "nutricion", "parenteral"],
                    },
                    {
                        "tipo": "caso",
                        "clave": "NI-2.9",
                        "titulo": "Composicion de nutricion parenteral no acorde con los requerimientos",
                        "palabras_clave": ["Composicion", "nutricion", "parenteral", "acorde", "requerimientos"],
                    },
                    {
                        "tipo": "caso",
                        "clave": "NI-2.10",
                        "titulo": "Administracion de nutricion parenteral no acorde con los requerimientos",
                        "palabras_clave": ["Administracion", "nutricion", "parenteral", "acorde", "requerimientos"],
                    },
                    {
                        "tipo": "caso",
                        "clave": "NI-2.11",
                        "titulo": "Aceptacion limitada de alimentos",
                        "palabras_clave": ["Aceptacion", "limitada", "alimentos"],
                    }
                ]
            },
            

            {
                "tipo": "subtema",
                "clave": "NI-3",
                "titulo": "Ingestion de liquidos",
                "descripcion": "Ingestion actual o estimada de liquidos comparada con las metas del paciente/cliente",
                "palabras_clave" : ["ingestion", "actual", "estimada", "liquidos", "comparada", "metas", "paciente", "cliente","hidratacion","consumo","hidrico","necesidad","balance","consumido","oral","via","agua","inadecuada","excesivo","bebida","adecuacion","suficiente","deficit","necesidades","restriccion"],
                "contenido": [
                    {
                        "tipo": "caso",
                        "clave": "NI-3.1",
                        "titulo": "Ingestion inadecuada (suboptima) de liquidos",
                        "palabras_clave": ["Ingestion", "Inadecuada", "liquidos"],
                    },
                    
                    {
                        "tipo": "caso",
                        "clave": "NI-3.2",
                        "titulo": "ingestion excesiva de liquidos",
                        "palabras_clave": ["Ingestion", "excesiva", "liquidos"],
                    },
                ]
            },

            {
                "tipo": "subtema",
                "clave": "NI-5",
                "titulo": "Nutrimentos",
                "descripcion": "Ingestion actual o estimada de grupos especificos de nutrimentos o nutrimentos únicos comparados con los niveles deseables",
                "palabras_clave" : ["ingestion", "actual", "estimada", "grupos especificos de nutrimenos", "nutrimentos únicos", "niveles deseables"],
                "contenido": [
                    {
                        "tipo": "caso",
                        "clave": "NI-5.1",
                        "titulo": "Requerimientos nutrimentales incrementados (especificar)",
                        "palabras_clave": ["requerimientos", "nutrimentales", "incrementados"],
                    },
                    
                    {
                        "tipo": "caso",
                        "clave": "NI-5.2",
                        "titulo": "Requerimientos energético-proteica indadecuada (suboptima)",
                        "palabras_clave": ["requerimientos", "energético", "inadecuada", "proteica","suboptimo"],
                    },
                    
                    {
                        "tipo": "caso",
                        "clave": "NI-5.3",
                        "titulo": "Requerimientos nutrimentales disminuidos (especificar)",
                        "palabras_clave": ["requerimientos", "nutrimentales", "disminuidos"],
                    },
                    
                    {
                        "tipo": "caso",
                        "clave": "NI-5.4",
                        "titulo": "Desequilibrio de nutrimentos",
                        "palabras_clave": ["desequilibrio", "nutrimentos"],
                    }
                ]
            }
        ]
    }
        

]
    
#SECCIoN DE ETIOLOGiA
#Etiologia es la ciencia centrada en el estudio de la causalidad. En medicina, se refiere al origen de las enfermedades.

#Se hará justo uso de etiologia para que el especialista ingresa la informacion que tiene, basado en su forma de trabajo se realizarán breves preguntas o se solicitará ingrese descripciones.

def obtener_etiologia():
    print('AGENTE de Proceso de Atencion Nutricional')
    etiologia = {}#diccionario para almacenar la informacion dada por el usuario.
    
    #para construir el diccionario se considera que esta informacion sea dada por el especialista, esta debe de permitir desarrollar las reglas de restriccion y de heuristica
    
    #propuesta inicial dada (PES NO considera factores economicos ni psicologicos, sin embargo se debe de considerar que derivarán en un problema nutricional)
    #para esta etapa aquellos factores que NO son nutrcionales serán definidos como reglas de restriccion, ya que al identificar esto se hará un descarte de inmediato. NOTA: No es lo optimo, pero dado el caso del agente por ahora se aplicará de esta manera.
    
    etiologia["Factores_clave"] = input("Ingrese etiologia: ").strip().split(' ')
    etiologia["Factores_clave"] = [j.strip().lower() for j in etiologia ["Factores_clave"]]
    
    return etiologia

def motor_de_inferencias(pan, etiologia):
    """Aplicar reglas de las Base de conocimiento para filtrar y puntuar"""
    
    # PRIMERO: verificar factores de descarte (regla totalmente restrictiva)
    descartes = verificacion_de_factores(etiologia["Factores_clave"])
    
    # Si hay factores de descarte, se rechazará inmediatamente
    if descartes:
        return f'Descartado: {descartes}'
    
    # SEGUNDO: Si pasa el filtro restrictivo, aplicar la evaluación flexible al PAN
    entrada = " ".join(etiologia["Factores_clave"])
    print(f"Analizando etiología: '{entrada}'\n")
    
    resultados = obtener_mejores_resultados(entrada, pan, top_n=5)
    
    if not resultados['mejores_casos']:
        return "No se encontraron casos que coincidan con la etiología proporcionada."
        
    # Formatear resultados
    diagnosticos = []
    for caso in resultados['mejores_casos']:
        diagnosticos.append({
            'caso_clave': caso['caso_clave'],
            'caso_titulo': caso['caso_titulo'],
            'puntuacion_total': caso['puntuacion'],
            'tema_pertenece': caso['tema_contexto'],
            'subtema_pertenece': caso['subtema_contexto'],
            'desglose': caso['desglose']
        })
        
    return diagnosticos

#-------------------REGLA DE RESTRICCIoN------------------------   
def verificacion_de_factores(factores_clave):
    """La regla es totalmente restrictiva - si aparece alguno de los términos psicológicos o económicos, se descarta inmediatamente"""
    descartes = []
    entrada_texto = " ".join(factores_clave).lower()
    
    palabras_entrada = entrada_texto.split()
    
    for categoria, config in Factores.items():
        for termino in config["terminos"]:
            termino_lower = termino.lower() 
            
            # Buscar coincidencia exacta de palabras que estén en el diccionario de factores psicológicos y económicos
            if termino_lower in palabras_entrada:
                descartes.append({
                    "categoria": categoria,
                    "termino": termino,
                    "justificacion": config["justificacion"] 
                })
    
    return descartes

#---------------------REGLA MIXTA--------------------------------------
#Esta seccion corresponde a una regla mixta la cual se basa en dos principios
#Prioridad: esta parte se encarga de hacer una heuristica, ya que se encarga de puntuar el numero de palabras clave coincidentes en la etiologia
    #se da peso diferentes a las coincidencias
#Refuerzo: Se encarga de hacer un descarte si la palabra del titulo del tema o subtema está

def evaluar_temas_y_subtemas(entrada, pan):
    """Evalúa temas y subtemas de forma integrada y flexible"""
    
    entrada_minusculas = entrada.lower()
    evaluacion_completa = []
    
    # Evaluar cada tema y sus subtemas simultáneamente
    for tema in pan:
        tema_clave = tema['clave']
        palabras_tema = tema.get('palabras_clave', [])
        
        # Evaluar tema
        coincidencias_tema = sum(1 for palabra in palabras_tema if palabra.lower() in entrada_minusculas)
        porcentaje_tema = coincidencias_tema / len(palabras_tema) if palabras_tema else 0
        
        # Evaluar subtemas del tema
        subtemas_evaluados = []
        for subtema in tema.get('contenido', []):
            palabras_subtema = subtema.get('palabras_clave', [])
            coincidencias_subtema = sum(1 for palabra in palabras_subtema if palabra.lower() in entrada_minusculas)
            porcentaje_subtema = coincidencias_subtema / len(palabras_subtema) if palabras_subtema else 0
            
            # Evaluar casos del subtema
            casos_evaluados = []
            for caso in subtema.get('contenido', []):
                palabras_caso = caso.get('palabras_clave', [])
                coincidencias_caso = sum(1 for palabra in palabras_caso if palabra.lower() in entrada_minusculas)
                porcentaje_caso = coincidencias_caso / len(palabras_caso) if palabras_caso else 0
                
                # Puntuación integrada del caso
                puntuacion_caso = (
                    porcentaje_caso * 0.65 +          # 65% peso al caso
                    porcentaje_subtema * 0.25 +       # 25% peso al subtema  
                    porcentaje_tema * 0.15            # 15% peso al tema
                )
                
                casos_evaluados.append({
                    'caso_clave': caso['clave'],
                    'caso_titulo': caso['titulo'],
                    'puntuacion': puntuacion_caso,
                    'coincidencias_caso': coincidencias_caso,
                    'porcentaje_caso': porcentaje_caso,
                    'desglose': {
                        'coincidencias_caso': f"{coincidencias_caso}/{len(palabras_caso)}",
                        'coincidencias_subtema': coincidencias_subtema,
                        'coincidencias_tema': coincidencias_tema
                    }
                })
            
            # Ordenar casos por puntuación
            casos_evaluados.sort(key=lambda x: x['puntuacion'], reverse=True)
            
            subtemas_evaluados.append({
                'subtema_clave': subtema['clave'],
                'subtema_titulo': subtema['titulo'],
                'coincidencias_subtema': coincidencias_subtema,
                'porcentaje_subtema': porcentaje_subtema,
                'mejor_caso': casos_evaluados[0] if casos_evaluados else None,
                'todos_casos': casos_evaluados
            })
        
        # Calcular puntuación general del tema
        mejor_subtema = max(subtemas_evaluados, key=lambda x: x['porcentaje_subtema']) if subtemas_evaluados else None
        mejor_caso = mejor_subtema['mejor_caso'] if mejor_subtema else None
        
        puntuacion_tema = (
            porcentaje_tema * 0.3 +
            (mejor_subtema['porcentaje_subtema'] * 0.5 if mejor_subtema else 0) +
            (mejor_caso['puntuacion'] * 0.2 if mejor_caso else 0)
        )
        
        evaluacion_completa.append({
            'tema_clave': tema_clave,
            'tema_titulo': tema['titulo'],
            'puntuacion_tema': puntuacion_tema,
            'coincidencias_tema': coincidencias_tema,
            'porcentaje_tema': porcentaje_tema,
            'mejor_subtema': mejor_subtema,
            'mejor_caso': mejor_caso,
            'todos_subtemas': subtemas_evaluados,
            'valido': puntuacion_tema >= 0.2  # Umbral bajo para permitir flexibilidad
        })
    
    return evaluacion_completa

def obtener_mejores_resultados(entrada, pan, top_n=3):
    """Obtiene los mejores resultados sin filtros tan estrictos como en el caso pasado (lo realizado anteriormente)"""
    
    evaluacion = evaluar_temas_y_subtemas(entrada, pan)
    
    # Filtrar temas válidos (con algún nivel de coincidencia)
    temas_validos = [t for t in evaluacion if t['valido']]
    
    # Si no hay temas válidos, tomar los 3 mejores aunque no se cumpla con el umbral
    if not temas_validos:
        temas_validos = sorted(evaluacion, key=lambda x: x['puntuacion_tema'], reverse=True)[:3]
    
    # Obtener todos los casos de temas válidos
    todos_casos = []
    for tema in temas_validos:
        for subtema in tema['todos_subtemas']:
            for caso in subtema['todos_casos']:
                # Agregar información del contexto
                caso['tema_contexto'] = tema['tema_titulo']
                caso['subtema_contexto'] = subtema['subtema_titulo']
                todos_casos.append(caso)
    
    # Ordenar todos los casos por puntuación
    todos_casos.sort(key=lambda x: x['puntuacion'], reverse=True)
    
    return {
        'mejores_casos': todos_casos[:top_n],
        'evaluacion_completa': evaluacion,
        'temas_detectados': [t['tema_clave'] for t in temas_validos],
        'justificacion': generar_justificacion_flexible(evaluacion, temas_validos)
    }

def generar_justificacion_flexible(evaluacion, temas_validos):
    """Genera una justificación detallada del proceso flexible"""
    
    justificacion = "EVALUACIÓN FLEXIBLE APLICADA:\n\n"
    
    for tema in evaluacion:
        estado = "VÁLIDO" if tema in temas_validos else "DESCARTADO"
        justificacion += f"TEMA: {tema['tema_titulo']} [{estado}]\n"
        justificacion += f"  • Coincidencias: {tema['coincidencias_tema']}\n"
        justificacion += f"  • Puntuación: {tema['puntuacion_tema']:.3f}\n"
        
        if tema['mejor_subtema']:
            justificacion += f"  • Mejor subtema: {tema['mejor_subtema']['subtema_titulo']}\n"
        if tema['mejor_caso']:
            justificacion += f"  • Mejor caso: {tema['mejor_caso']['caso_titulo']}\n"
        
        justificacion += "\n"
    
    return justificacion

# Función para evaluar de manera flexible
def evaluar_casos_filtrados_flexible(entrada, tema_valido, subtemas_validos, pan):
    """Versión flexible"""
    
    resultados = []
    tema_data = next((t for t in pan if t['clave'] == tema_valido), None)
    
    if not tema_data:
        return resultados
    
    # Si no se especifican subtemas válidos, evaluar todos
    subtemas_a_evaluar = subtemas_validos if subtemas_validos else [
        subtema['clave'] for subtema in tema_data.get('contenido', [])
    ]
    
    for subtema in tema_data.get('contenido', []):
        if subtema['clave'] in subtemas_a_evaluar:
            for caso in subtema.get('contenido', []):
                evaluacion = evaluar_caso_flexible(entrada, caso, tema_data, subtema)
                resultados.append(evaluacion)
    
    return sorted(resultados, key=lambda x: x['puntuacion_total'], reverse=True)

def evaluar_caso_flexible(entrada, caso, tema_padre, subtema_padre):
    """Versión flexible de evaluación de caso"""
    
    entrada_minusculas = entrada.lower()
    palabras_caso = caso.get('palabras_clave', [])
    
    # Coincidencias con pesos flexibles
    coincidencias_caso = sum(1 for palabra in palabras_caso if palabra.lower() in entrada_minusculas)
    porcentaje_caso = coincidencias_caso / len(palabras_caso) if palabras_caso else 0
    
    palabras_subtema = subtema_padre.get('palabras_clave', [])
    coincidencias_subtema = sum(1 for palabra in palabras_subtema if palabra.lower() in entrada_minusculas)
    porcentaje_subtema = coincidencias_subtema / len(palabras_subtema) if palabras_subtema else 0
    
    palabras_tema = tema_padre.get('palabras_clave', [])
    coincidencias_tema = sum(1 for palabra in palabras_tema if palabra.lower() in entrada_minusculas)
    porcentaje_tema = coincidencias_tema / len(palabras_tema) if palabras_tema else 0
    
    # Heurística flexible que permite casos donde permite que otros niveles sean bajos
    puntuacion = (
        (porcentaje_caso * 0.7) +           # 70% peso al caso (más importante)
        (porcentaje_subtema * 0.2) +        # 20% peso al subtema  
        (porcentaje_tema * 0.1)             # 10% peso al tema (menos importante)
    )
    
    return {
        'caso_clave': caso['clave'],
        'caso_titulo': caso['titulo'],
        'subtema_pertenece': subtema_padre['clave'],
        'tema_pertenece': tema_padre['clave'],
        'puntuacion_total': puntuacion,
        'desglose': {
            'coincidencias_caso': f"{coincidencias_caso}/{len(palabras_caso)}",
            'porcentaje_caso': f"{porcentaje_caso:.2%}",
            'coincidencias_subtema': coincidencias_subtema,
            'coincidencias_tema': coincidencias_tema,
            'porcentaje_subtema': f"{porcentaje_subtema:.2%}",
            'porcentaje_tema': f"{porcentaje_tema:.2%}"
        }
    }
    
    
if __name__ == "__main__":
     
    datos = obtener_etiologia()
    
    print("\n--- Razonamiento del Agente ---")
    
    # Reemplazar solo la línea del motor de inferencias
    diagnosticos = motor_de_inferencias(PAN, datos)
    
    # Mostrar resultados (manteniendo tu formato original)
    if isinstance(diagnosticos, str):
        print(diagnosticos)
    else:
        for resultado in diagnosticos:
            print(f"Caso: {resultado['caso_clave']} - Puntuacion: {resultado['puntuacion_total']:.2f}")
            print(f"  Desglose: {resultado['desglose']}")