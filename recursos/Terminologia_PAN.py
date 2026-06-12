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
                "titulo": "Ingestion via oral o apoyo nutricio",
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
                "clave": "NI-4",
                "titulo": "Sustancias bioactivas",
                "descripcion": "Ingestion actual o estimada de sustancias bioactivas, incluyendo componentes unicos o multiples de alimentos funcionales, ingredientes, suplementos dieteticos, alcohol",
                "palabras_clave" : ['ingestion','sustancias', 'bioactivas', 'componentes', 'unicos', 'multiples', 'alimentos', 'funcionales', 'ingredientes', 'suplementos', 'dieteticos', 'alcohol', 'betacarotenos','flavonoides', 'licopeno', 'reverastrol', 'antioxidantes', 'zeaxantina', 'carotenoide', 'fitoquimicos', 'fitonutriente', 'propiedades', 'vegetales', 'acidos', 'fenolicos', 'beneficiosas', 'nutrientes'],
                "contenido": [
                    {
                        "tipo": "caso",
                        "clave": "NI-4.1",
                        "titulo": "Ingestion inadecuada (suboptima) de sustancias bioactivas (especificar)",
                        "palabras_clave": ['ingestion','inadecuada','sustancias', 'bioactivas', 'betacarotenos','flavonoides', 'licopeno', 'reverastrol', 'antioxidantes', 'zeaxantina', 'carotenoide', 'fitoquimicos', 'fitonutriente', 'propiedades', 'vegetales', 'acidos', 'fenolicos', 'beneficiosas', 'nutrientes'],
                        "contenido": [
                            {
                                "tipo": "subcaso",
                                "clave": "NI-4.1.1",
                                "titulo": "Ingestion inadecuada (suboptima) de esteres de estanoles vegetales",
                                "palabras_clave": ["esteres", "fitoesteroles", "competidores de colesterol", "bioactivos", "compuesto bioactivo", "alimentos funcionales", "estanoles vegetales"]
                            },
                            {
                                "tipo": "subcaso",
                                "clave": "NI-4.1.2",
                                "titulo": "Ingestion inadecuada (suboptima) de esteres de esteroles vegetales",
                                "palabras_clave": ["fitoesteroles", "esteres de esteroles", "esteroles", "competidores del colesterol", "esteres", "compuestos bioactivos"]
                            },
                            {
                                "tipo": "subcaso",
                                "clave": "NI-4.1.3",
                                "titulo": "Ingestion inadecuada (suboptima) de proteina de soya",
                                "palabras_clave": ["dieta vegetariana sin otra fuente de proteina vegetal", "proteina vegetal", "alimento funcional", "soya", "bajo consumo de proteina vegetal", "consumo deficiente de proteina vegetal", "paciente vegetariano con bajo aporte proteico"]
                            },
                            {
                                "tipo": "subcaso",
                                "clave": "NI-4.1.4",
                                "titulo": "Ingestion inadecuada (suboptima) de psyllium",
                                "palabras_clave": [" consumo de fibra soluble bajo", "ingestion de fibra soluble baja", "estreñimiento por bajo consumo de fibra soluble" "Metamucil", "ingestion disminuida de fibra soluble", "fibra soluble en deficiencia", "deficiencia de fibra soluble" ]
                            },
                            {
                                "tipo": "subcaso",
                                "clave": "NI-4.1.5",
                                "titulo": "Ingestion inadecuada (suboptima) de β-glucanos",
                                "palabras_clave": ["deficiencia de β-glucanos", "deficiencia de beta glucanos", " fitoquimicos deficiencia", "no hay consumo de fitoquimicos", "sustancias bioactivas", "compuesto bioactivo"]
                            },
                        ]
                    },
                    
                    {
                        "tipo": "caso",
                        "clave": "NI-4.2",
                        "titulo": "Ingestion execesiva de susutancias bioactivas (especificar)",
                        "palabras_clave": ["exceso de sustancias bioactivas", "compuestos bioactivos en exceso", "suplementacion excesiva de fitoquimicos", "suplementacion innecesaria de compuestos bioactivos", "exceso de betacarotenos", "exceso de esteroles", "suplementacion innecesarias de fitoquimicos", "suplementacion excesiva de compuestos bioactivos "],
                        "contenido": [
                            {
                                "tipo": "subcaso",
                                "clave": "NI-4.2.1",
                                "titulo": "Ingestion excesiva de esteres de estanoles vegetales",
                                "palabras_clave": ["ingesta excesiva de estanoles vgetales", "exceso de consumo de estanoles", "sitosterolemia", "estanoles en exceso", "suplementacion excesiva de estenoles", "ingesta excesiva de esteres de estanoles vegetales"]
                            },
                            {
                                "tipo": "subcaso",
                                "clave": "NI-4.2.2",
                                "titulo": "Ingestion excesiva de esteres de esteroles vegetales",
                                "palabras_clave": ["exceso de consumo de esteroles vegetales", "consumo excesivo de esteroles vegetales", "consumo en exceso de esteroles", "ingesta excesiva de esteroles", "suplementacion excesiva de de esteroles", "sitosterolemia", "esteroles en exceos"]
                            },
                            {
                                "tipo": "subcaso",
                                "clave": "NI-4.2.3",
                                "titulo": "Ingestion excesiva de proteína de soya",
                                "palabras_clave": ["consumo excesivo de proteina de soya", "consumo inecesario de proteina de soya", "ingesta excesiva de proteina de soya", "ingesta en exceso de proteina de soya", "ingestion innecesaeria de proteina de soya" ]
                            },
                            {
                                "tipo": "subcaso",
                                "clave": "NI-4.2.4",
                                "titulo": "Ingestion excesiva de psyllium",
                                "palabras_clave": ["ingestion excesiva de fibra soluble", "consumo excesivo de fibra soluble", "consumo mayor al requerimiento de fibra soluble", "consumo inecesario de Metamuzil", "exceso de fibra soluble", "exceso de fibra soluble", "fibra soluble en exceso"]
                            },
                            {
                                "tipo": "subcaso",
                                "clave": "NI-4.2.5",
                                "titulo": "Ingestion excesiva de β-glucanos",
                                "palabras_clave": ["exceso de β-glucanos", "exceso de betaglucanos", "exceso de beta glucanos", "compuesto bioactivo en exceso", "consumo excesivo de fitoquimicos", "consumo excesivo de betaglucanos"]
                            },
                            {
                                "tipo": "subcaso",
                                "clave": "NI-4.2.6",
                                "titulo": "Ingestion excesiva de aditivos de alimentos",
                                "palabras_clave": ["consumo excesivo de sorbitol" , "ingesta excesiva de sorbitol", "consumo excesivo de jarabe de alta fructosa", "consumo excesivo de alimentos con colorantes artficiales", "consumo excesivo de alimentos con nitratos/nitritos", "consumo excesivo de alimentos con jarabe de alta fructosa", "consumo excesivo de alimentos con saborizantes artificiales", "consumo frecuente de ultraprocesados", "exceso de azucar"]
                            },
                            {
                                "tipo": "subcaso",
                                "clave": "NI-4.2.7",
                                "titulo": "Ingestion excesiva de cafeina",
                                "palabras_clave": ["exceso", "cafeina", "exceso de cafe", "ingestion en exceso de cafe"]
                            },
                        ]
                    },
                    
                    {
                        "tipo": "caso",
                        "clave": "NI-4.3",
                        "titulo": "Ingestion excesiva de alcohol",
                        "palabras_clave": ["alcohol", "consumo excesivo de alcohol", "bebida alcoholica", "ingesta de alcohol", "alcoholismo", "alcohol frecuente"],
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
                    },

                    {
                        "tipo": "caso",
                        "clave": "NI-5.5",
                        "titulo": "Lipidos y colesterol",
                        "palabras_clave": ["lipidos", "colesterol", "consumo de lipidos", "ingesta de lipidos"],
                        "contenido": [
                            {
                                "tipo": "subcaso",
                                "clave": "NI-5.5.1",
                                "titulo": "Ingestion inadecuada (suboptima) de lipidos",
                                "palabras_clave": ["ingestion", "inadecuada", "suboptima", "lipidos", "grasas", "consumo bajo"]
                            },
                            {
                                "tipo": "subcaso",
                                "clave": "NI-5.5.2",
                                "titulo": "Ingestion excesiva de lipidos",
                                "palabras_clave": ["ingestion alta", "ingesta excesiva", "exceso de lipidos", "exceso de grasas", "consumo alto de grasa"]
                            },
                            {
                                "tipo": "subcaso",
                                "clave": "NI-5.5.3",
                                "titulo": "Ingestion de tipos de lipidos no acorde con los requerimientos (especificar)",
                                "palabras_clave": ["lipidos", "no acorde a requerimientos", "ingestion inadecuada"]
                            },
                                                        
                        ]
                    },
                    {
                        "tipo": "caso",
                        "clave": "NI-5.6",
                        "titulo": "Proteina",
                        "palabras_clave": ["proteina", "ingestion de proteina inadecuada", "ingesta proteica", "consumo de proteina", "requerimiento proteico", "proteico"],
                        "contenido": [
                            {
                                "tipo": "subcaso",
                                "clave": "NI-5.6.1",
                                "titulo": "Ingestion inadecuada (suboptima) de proteina",
                                "palabras_clave": ["hipoproteica", "deficit proteico", "ingesta bajo de proteina", "ingestion disminuida de proteina", "ingesta insuficiente de proteina", "proteina deficiente", "ingesta proteica muy baja", "consumo bajo de proteina"]
                            },
                            {
                                "tipo": "subcaso",
                                "clave": "NI-5.6.2",
                                "titulo": "Ingestion excesiva de proteina",
                                "palabras_clave": ["ingesta muy alta de proteina", "ingesta proteica excesiva", "ingesta proteica en exceso", "exceso proteico", "consumo arriba del reuquerimiento proteico", "ingesta proteica mayor a lo requerido"]
                            },
                            {
                                "tipo": "subcaso",
                                "clave": "NI-5.6.3",
                                "titulo": "Ingestion de tipos de proteinas no acorde con los requerimientos (especificar)",
                                "palabras_clave": ["ingestion proteica inadecuada", "ingestion proteica no acorde", "proteina no adecuada", "proteina animal", "proteina vegetal", "tipo de proteina"]
                            },
                                                        
                        ]
                    },
                    {
                        "tipo": "caso",
                        "clave": "NI-5.7",
                        "titulo": "Aminoacidos",
                        "palabras_clave": ["aminoacidos", "dieta polimerica"],
                        "contenido": [
                            {
                                "tipo": "subcaso",
                                "clave": "NI-5.7.1",
                                "titulo": "Ingestion de tipos de aminoacidos no acorde con los requerimientos (especificar)",
                                "palabras_clave": ["aminoacidos no acorde", "aminoacidos", "ingesta", "requerimientos", "ingestion de tipo de aminoacidos", "requerimientos especificos de aminoacidos"],
                            },
                                                        
                        ]
                    },
                    {
                        "tipo": "caso",
                        "clave": "NI-5.8",
                        "titulo": "Hidratos de carbono y fibra",
                        "palabras_clave": ["hidratos de carbono", "carbohidratos", "cereales", "hidratos de carbono y fibra", "carbohidratos y fibra", "hidratos de carbomo y requerimientos"],
                        "contenido": [
                            {
                                "tipo": "subcaso",
                                "clave": "NI-5.8.1",
                                "titulo": "Ingestion inadecuada (suboptima) de hidratos de carbono",
                                "palabras_clave": ["ingestion inadecuada", "ingestion de carbohidatos", "ingestion de hidratos de carbono", "consumo de hidratos de carbono", "consumo de carbohidratos", "consumo inadecuado de carbohidratos", "consumo insuficiente de hidratos de carbono"]
                            },
                            {
                                "tipo": "subcaso",
                                "clave": "NI-5.8.2",
                                "titulo": "Ingestion excesiva de hidratos de carbono",
                                "palabras_clave": ["ingestion excesiva de hidratos de carbono", "consumo de hidratos de carbono excesivo", "ingesta de carbohidratos excesiva", "ingesta de carbohidratos mayor a lo requerido", "consumo de carboohidratos mayor a lo requerido", "exceso de hidratos de carbono", "exceso de carbohidratos"]
                            },
                            {
                                "tipo": "subcaso",
                                "clave": "NI-5.8.3",
                                "titulo": "Ingestion de tipos de hidratos de carbono no acorde con los requerimientos (especificar)",
                                "palabras_clave": ["ingestion carbohidratos no acorde", "ingesta no acorde hidratos de carbono", "carbohidratos no acorde a requerimientos", "ingesta inadecuada de carbohidratos", "carbohidratos no adecuados", "hidratos de carbono ingestion no adecuada", "consumo inadecuado hidratos de carbono", "carbohidratos y requerimientos"]
                            },
                            {
                                "tipo": "subcaso",
                                "clave": "NI-5.8.4",
                                "titulo": "Ingestion inconsistente de hidratos de carbono",
                                "palabras_clave": ["ingestion inadecuada hidratos de carbono", "ingestion inconsistente", "ingesta inconsistente", "inconsistenete de hidratos de carbono", "inconsistente de carbohidratos", "ingesta baja de carbohidratos", "ingesta baja de hidratos de carbono", "ingestion baja de hidratos de carbono", "ingestion menor a requerimientos de carbohidratos", "ingestion menor a requerimientos de hidratos de carbono", "consumo menor a requerimientos de carbohidratos", "consumo bajo de carbohidratos", "consumo bajo de hidratos de carbono", "hipocarbonatada"],
                            },
                            {
                                "tipo": "subcaso",
                                "clave": "NI-5.8.5",
                                "titulo": "Ingestion inadecuada (suboptima) de fibra",
                                "palabras_clave": ["fibra", "ingestion baja de fibra", "consumo bajo de fibra", "consumo menor al requerido de fibra", "ingesta disminuida de fibra", "ingesta baja de fibra", "ingesta menor al requerimiento de fibra"]
                            },
                            {
                                "tipo": "subcaso",
                                "clave": "NI-5.8.6",
                                "titulo": "Ingestion excesiva de fibra",
                                "palabras_clave": ["fibra", "ingestion alta de fibra", "consumo mayor de fibra", "consumo mayor al requerido de fibra", "ingesta aumentada de fibra", "ingesta alta de fibra", "ingesta mayor al requerimiento de fibra"]
                            },                            
                        ]
                    },
                    {
                        "tipo": "caso",
                        "clave": "NI-5.9",
                        "titulo": "Vitaminas",
                        "palabras_clave": ["vitaminas", "vitamina", "vitamina A", "vitamina C", "vitamina D", "vitamina K", "vitamina E","consumo de vitaminas"],
                        "contenido": [
                            {
                                "tipo": "subcaso",
                                "clave": "NI-5.9.1",
                                "titulo": "Ingestion inadecuada de vitaminas (especificar)",
                                "palabras_clave": [],
                                "contenido": [
                                    {
                                        "tipo": "punto",
                                        "clave": "NI-5.9.1.1",
                                        "Nombre": "A"
                                    },
                                    {
                                        "tipo": "punto",
                                        "clave": "NI-5.9.1.2",
                                        "Nombre": "C"
                                    },
                                    {
                                        "tipo": "punto",
                                        "clave": "NI-5.9.1.3",
                                        "Nombre": "D"
                                    },
                                    {
                                        "tipo": "punto",
                                        "clave": "NI-5.9.1.4",
                                        "Nombre": "E"
                                    },
                                    {
                                        "tipo": "punto",
                                        "clave": "NI-5.9.1.5",
                                        "Nombre": "K"
                                    },
                                    {
                                        "tipo": "punto",
                                        "clave": "NI-5.9.1.6",
                                        "Nombre": "Tiamina"
                                    },
                                    {
                                        "tipo": "punto",
                                        "clave": "NI-5.9.1.7",
                                        "Nombre": "Riboflavina"
                                    },
                                    {
                                        "tipo": "punto",
                                        "clave": "NI-5.9.1.8",
                                        "Nombre": "Niacina"
                                    },
                                    {
                                        "tipo": "punto",
                                        "clave": "NI-5.9.1.9",
                                        "Nombre": "Folatos"
                                    },
                                    {
                                        "tipo": "punto",
                                        "clave": "NI-5.9.1.10",
                                        "Nombre": "B6"
                                    },
                                    {
                                        "tipo": "punto",
                                        "clave": "NI-5.9.1.11",
                                        "Nombre": "B12"
                                    },
                                    {
                                        "tipo": "punto",
                                        "clave": "NI-5.9.1.12",
                                        "Nombre": "Acido pantotenico"
                                    },
                                    {
                                        "tipo": "punto",
                                        "clave": "NI-5.9.1.13",
                                        "Nombre": "Biotina"
                                    },
                                ]
                            },
                            {
                                "tipo": "subcaso",
                                "clave": "NI-5.9.2",
                                "titulo": "Ingestion excesiva de vitaminas (especificar)",
                                "palabras_clave": ["vitaminosis", "consumo alto de vitamias", "ingesta alta de vitaminas", "ingesta mayor al requerimiento de vitaminas"],
                                "contenido": [
                                    {
                                        "tipo": "punto",
                                        "clave": "NI-5.9.2.1",
                                        "Nombre": "A"
                                    },
                                    {
                                        "tipo": "punto",
                                        "clave": "NI-5.9.2.2",
                                        "Nombre": "C"
                                    },
                                    {
                                        "tipo": "punto",
                                        "clave": "NI-5.9.2.3",
                                        "Nombre": "D"
                                    },
                                    {
                                        "tipo": "punto",
                                        "clave": "NI-5.9.2.4",
                                        "Nombre": "E"
                                    },
                                    {
                                        "tipo": "punto",
                                        "clave": "NI-5.9.2.5",
                                        "Nombre": "K"
                                    },
                                    {
                                        "tipo": "punto",
                                        "clave": "NI-5.9.2.6",
                                        "Nombre": "Tiamina"
                                    },
                                    {
                                        "tipo": "punto",
                                        "clave": "NI-5.9.2.7",
                                        "Nombre": "Riboflavina"
                                    },
                                    {
                                        "tipo": "punto",
                                        "clave": "NI-5.9.2.8",
                                        "Nombre": "Niacina"
                                    },
                                    {
                                        "tipo": "punto",
                                        "clave": "NI-5.9.2.9",
                                        "Nombre": "Folatos"
                                    },
                                    {
                                        "tipo": "punto",
                                        "clave": "NI-5.9.2.10",
                                        "Nombre": "B6"
                                    },
                                    {
                                        "tipo": "punto",
                                        "clave": "NI-5.9.2.11",
                                        "Nombre": "B12"
                                    },
                                    {
                                        "tipo": "punto",
                                        "clave": "NI-5.9.2.12",
                                        "Nombre": "Acido pantotenico"
                                    },
                                    {
                                        "tipo": "punto",
                                        "clave": "NI-5.9.2.13",
                                        "Nombre": "Biotina"
                                    },
                                ]
                            },                           
                        ]
                    }, 
                    
                    {
                        "tipo": "caso",
                        "clave": "NI-5.10",
                        "titulo": "Minerales",
                        "palabras_clave": ["minerales", "mineral", "calcio", "cloro", "ingesta de minerales"],
                        "contenido": [
                            {
                                "tipo": "subcaso",
                                "clave": "NI-5.10.1",
                                "titulo": "Ingestion inadecuada (suboptima) de minerales (especificar)",
                                "palabras_clave": [],
                                "contenido": [
                                    {
                                        "tipo": "punto",
                                        "clave": "NI-5.10.1.1",
                                        "Nombre": "Calcio"
                                    },
                                    {
                                        "tipo": "punto",
                                        "clave": "NI-5.10.1.2",
                                        "Nombre": "Cloro"
                                    },
                                    {
                                        "tipo": "punto",
                                        "clave": "NI-5.10.1.3",
                                        "Nombre": "Hierro"
                                    },
                                    {
                                        "tipo": "punto",
                                        "clave": "NI-5.10.1.4",
                                        "Nombre": "Magnesio"
                                    },
                                    {
                                        "tipo": "punto",
                                        "clave": "NI-5.10.1.5",
                                        "Nombre": "Potasio"
                                    },
                                    {
                                        "tipo": "punto",
                                        "clave": "NI-5.10.1.6",
                                        "Nombre": "Fosforo"
                                    },
                                    {
                                        "tipo": "punto",
                                        "clave": "NI-5.10.1.7",
                                        "Nombre": "Sodio"
                                    },
                                    {
                                        "tipo": "punto",
                                        "clave": "NI-5.10.1.8",
                                        "Nombre": "Zinc"
                                    },
                                    {
                                        "tipo": "punto",
                                        "clave": "NI-5.10.1.9",
                                        "Nombre": "Sulfato"
                                    },
                                    {
                                        "tipo": "punto",
                                        "clave": "NI-5.10.1.10",
                                        "Nombre": "Fluoruro"
                                    },
                                    {
                                        "tipo": "punto",
                                        "clave": "NI-5.10.1.11",
                                        "Nombre": "Cobre"
                                    },
                                    {
                                        "tipo": "punto",
                                        "clave": "NI-5.10.1.12",
                                        "Nombre": "Yodo"
                                    },
                                    {
                                        "tipo": "punto",
                                        "clave": "NI-5.10.1.13",
                                        "Nombre": "Selenio"
                                    },
                                    {
                                        "tipo": "punto",
                                        "clave": "NI-5.10.1.14",
                                        "Nombre": "Manganeso"
                                    },
                                    {
                                        "tipo": "punto",
                                        "clave": "NI-5.10.1.15",
                                        "Nombre": "Cromo"
                                    },                                                                      
                                    {
                                        "tipo": "punto",
                                        "clave": "NI-5.10.1.16",
                                        "Nombre": "Molibdeno"
                                    },
                                    {
                                        "tipo": "punto",
                                        "clave": "NI-5.10.1.17",
                                        "Nombre": "Boro"
                                    },                                                                      
                                    {
                                        "tipo": "punto",
                                        "clave": "NI-5.10.1.18",
                                        "Nombre": "Cobalto"
                                    },
                                ]
                            },
                            {
                                "tipo": "subcaso",
                                "clave": "NI-5.10.2",
                                "titulo": "Ingestion excesiva de minerales (especificar)",
                                "palabras_clave": ["ingesta alta de minerales", "ingestion de minerales alta", "consumo alto de minerales", "consumo excesivo de minerales", "exceso de minerales"],
                                "contenido": [
                                    {
                                        "tipo": "punto",
                                        "clave": "NI-5.10.2.1",
                                        "Nombre": "Calcio"
                                    },
                                    {
                                        "tipo": "punto",
                                        "clave": "NI-5.10.2.2",
                                        "Nombre": "Cloro"
                                    },
                                    {
                                        "tipo": "punto",
                                        "clave": "NI-5.10.2.3",
                                        "Nombre": "Hierro"
                                    },
                                    {
                                        "tipo": "punto",
                                        "clave": "NI-5.10.2.4",
                                        "Nombre": "Magnesio"
                                    },
                                    {
                                        "tipo": "punto",
                                        "clave": "NI-5.10.2.5",
                                        "Nombre": "Potasio"
                                    },
                                    {
                                        "tipo": "punto",
                                        "clave": "NI-5.10.2.6",
                                        "Nombre": "Fosforo"
                                    },
                                    {
                                        "tipo": "punto",
                                        "clave": "NI-5.10.2.7",
                                        "Nombre": "Sodio"
                                    },
                                    {
                                        "tipo": "punto",
                                        "clave": "NI-5.10.2.8",
                                        "Nombre": "Zinc"
                                    },
                                    {
                                        "tipo": "punto",
                                        "clave": "NI-5.10.2.9",
                                        "Nombre": "Sulfato"
                                    },
                                    {
                                        "tipo": "punto",
                                        "clave": "NI-5.10.2.10",
                                        "Nombre": "Fluoruro"
                                    },
                                    {
                                        "tipo": "punto",
                                        "clave": "NI-5.10.2.11",
                                        "Nombre": "Cobre"
                                    },
                                    {
                                        "tipo": "punto",
                                        "clave": "NI-5.10.2.12",
                                        "Nombre": "Yodo"
                                    },
                                    {
                                        "tipo": "punto",
                                        "clave": "NI-5.10.2.13",
                                        "Nombre": "Selenio"
                                    },
                                    {
                                        "tipo": "punto",
                                        "clave": "NI-5.10.2.14",
                                        "Nombre": "Manganeso"
                                    },
                                    {
                                        "tipo": "punto",
                                        "clave": "NI-5.10.2.15",
                                        "Nombre": "Cromo"
                                    },                                                                      
                                    {
                                        "tipo": "punto",
                                        "clave": "NI-5.10.2.16",
                                        "Nombre": "Molibdeno"
                                    },
                                    {
                                        "tipo": "punto",
                                        "clave": "NI-5.10.2.17",
                                        "Nombre": "Boro"
                                    },                                                                      
                                    {
                                        "tipo": "punto",
                                        "clave": "NI-5.10.2.18",
                                        "Nombre": "Cobalto"
                                    },
                                ]
                            },                           
                        ]
                    },
                    
                    {
                        "tipo": "caso",
                        "clave": "NI-5.11",
                        "titulo": "Multi-nutrimentos",
                        "palabras_clave": ["multinutrimentos", "suplementos", "suplementacion", "nutrimentos aislados", "nutraceuticos", "multi-nutrientes"],
                        "contenido": [
                            {
                                "tipo": "subcaso",
                                "clave": "NI-5.11.1",
                                "titulo": "Prediccion de ingestion inadecuada (suboptima) de nutrimentos (especificar)",
                                "palabras_clave": ["ingesta de nutrimentos muy baja", "consumo bajo de nutrimentos", "consumo disminuido de nutrientes", "ingesta baja de nutrientes"],                  
                            },
                            {
                                "tipo": "subcaso",
                                "clave": "NI-5.11.2",
                                "titulo": "Prediccion de ingestion excesiva de nutrimentos (especificar)",
                                "palabras_clave": ["ingesta excesiva de nutrientes", "consumo de suplementos innecesarios", "consumo innecesario de suplementos nutricionales", "suplementos nutricionales"],
                            },                           
                        ]
                    },
                    
                       
                ]
            }
        ]
    },
    
    {
        "tipo": "tema",
        "clave": "NC",
        "titulo": "Clinicos",
        "descripcion": "Problemas/hallazgos nutricios identificados que se relacionan a condiciones medicas o fisicas",  
        "palabras_clave": ["condicion medica", "condicion fisica", "condiciones fisicas", "condiciones medicas", "disfagia", "dificultades relacionadas a la condicion"],
        "contenido":[
                {
                "tipo": "subtema",
                "clave": "NC-1",
                "titulo": "Funcional",
                "descripcion": "Cambios en las funciones fisicas o mecanicas que interfieren o previenen consecuencias nutricionales deseables",
                "palabras_clave" : ["cambios en condiciones fisicas", "cambios en condiciones mecanicas", "enfermedad relacionada a estado nutricional", "enfermedad asociada a estado nutricional"],
                "contenido": [
                    {
                        "tipo": "caso",
                        "clave": "NC-1.1",
                        "titulo": "Dificultad para deglutir",
                        "palabras_clave": ["disfagia", "dificultad para deglutir", "dificultad en la deglucion"],
                    },
                    {
                        "tipo": "caso",
                        "clave": "NC-1.2",
                        "titulo": "Dificultad para morder/masticar (Dificultad masticatoria)",
                        "palabras_clave": ["dificultad", "masticar", "morder",],
                    },
                    {
                        "tipo": "caso",
                        "clave": "NC-1.3",
                        "titulo": "Dificultades relacionadas con la lactancia",
                        "palabras_clave": ["lactancia", "dificultad"],
                    },
                    {
                        "tipo": "caso",
                        "clave": "NC-1.4",
                        "titulo": "Funcion gastrointestinal (GI) alterada",
                        "palabras_clave": ["problemas gastrointestinales", "funcion gastrointestinal alterada", "alteraciones gastrointestinales"],
                    },
                    {
                        "tipo": "caso",
                        "clave": "NC-1.5",
                        "titulo": "Prediccion de dificultades relacionadas con la lactancia",
                        "palabras_clave": ["prediccion ", "lactancia", "dificultad de lactancia", "prediccion de problamas en lactancia"],
                    }
                ]
                },
                
                {
                "tipo": "subtema",
                "clave": "NC-2",
                "titulo": "Bioquimicos",
                "descripcion": "Cambios en la capacidad para metabolizar nutrimentos como resultado de medicamentos, cirugia o indicado por resultados de valores de laboratorio",
                "palabras_clave" : ["capacidad de absorver", "capacidad de metabolizar", "causada por medicamentos", "dificultad epara digerir nutrimentos", "dificultad para metabolizar nutrientes"],
                "contenido": [
                    {
                        "tipo": "caso",
                        "clave": "NC-2.1",
                        "titulo": "Alteracion de en utilizacion de nutrimentos",
                        "palabras_clave": ["alteraciones", "uso", "utilizacion", "nutrientes"],
                    },
                    {
                        "tipo": "caso",
                        "clave": "NC-2.2",
                        "titulo": "Valores de laboratorio relacionados con la nutricion alterados (especificar)",
                        "palabras_clave": ["laboratorios", "alterados"],
                    },
                    {
                        "tipo": "caso",
                        "clave": "NC-2.3",
                        "titulo": "Interaccion alimento-medicamento (especificar)",
                        "palabras_clave": ["interaccion alimento y medicamento", "interacion farmaco-nutriente", "interaccion farmaco- nutrimento"],
                    },
                    {
                        "tipo": "caso",
                        "clave": "NC-2.4",
                        "titulo": "Prediccion de interaccion alimento-medicamento",
                        "palabras_clave": ["prediccion interaccion alimento nutrimento", "prediccion interaccion alimento nutriente"],
                    },
                    {
                        "tipo": "caso",
                        "clave": "NC-2.5",
                        "titulo": "Tasa de crecimiento por debajo de lo separado",
                        "palabras_clave": ["tasa de crecimiento baja", "tasa de crecimiento menor", "tasa de crecimiento mas baja"],
                    }
                ]
                },
                
                {
                "tipo": "subtema",
                "clave": "NC-3",
                "titulo": "Peso",
                "descripcion": "Peso cronico o cambio de estado de peso corporal comparado con peso habitual o deseado",
                "palabras_clave" : [],
                "contenido": [
                    {
                        "tipo": "caso",
                        "clave": "NC-3.1",
                        "titulo": "Bajo peso",
                        "palabras_clave": [],
                    },
                    {
                        "tipo": "caso",
                        "clave": "NC-3.2",
                        "titulo": "Perdida de peso no intencional",
                        "palabras_clave": [],
                    },
                    {
                        "tipo": "caso",
                        "clave": "NC-3.3",
                        "titulo": "Sobrepeso/obesidad",
                        "palabras_clave": [],
                        "contenido":[
                            {
                                "tipo": "subcaso",
                                "clave": "NC-3.3.1",
                                "titulo": "Sobrepeso, adulto o pediatrico",
                                "palabras_clave": []
                            },
                            {
                                "tipo": "subcaso",
                                "clave": "NC-3.3.2",
                                "titulo": "Obesidad, pediatrico",
                                "palabras_clave": []
                            },
                            {
                                "tipo": "subcaso",
                                "clave": "NC-3.3.3",
                                "titulo": "Obsesidad, clase I",
                                "palabras_clave": []
                            },
                            {
                                "tipo": "subcaso",
                                "clave": "NC-3.3.4",
                                "titulo": "Obsesidad, clase II",
                                "palabras_clave": []
                            },
                            {
                                "tipo": "subcaso",
                                "clave": "NC-3.3.5",
                                "titulo": "Obsesidad, clase III",
                                "palabras_clave": []
                            },
                        ]
                    },
                    {
                        "tipo": "caso",
                        "clave": "NC-3.4",
                        "titulo": "Aumento de peso no intencional",
                        "palabras_clave": [],
                    },
                    {
                        "tipo": "caso",
                        "clave": "NC-3.5",
                        "titulo": "Tasa de crecimiento por debajo de lo esperado",
                        "palabras_clave": [],
                    },
                    {
                        "tipo": "caso",
                        "clave": "NC-3.6",
                        "titulo": "Tasa de crecimiento excesiva",
                        "palabras_clave": [],
                    }   
                ]
                },
                
                {
                "tipo": "subtema",
                "clave": "NC-4",
                "titulo": "Desordenes de malnutricion",
                "descripcion": "Consecuencias en la salud debido a ingestion energetica/de nutrimentos inadecuada o excesiva comparada con requerimientos fisiologicos y/o utilizacion",
                "palabras_clave" : [],
                "contenido": [
                    {
                        "tipo": "caso",
                        "clave": "NC-4.1",
                        "titulo": "Malnutricion (desnutricion)",
                        "palabras_clave": [],
                        "contenido":[
                            {
                                "tipo": "subcaso",
                                "clave": "NC-4.1.1",
                                "titulo": "Malnutricion relacionada a inanicion",
                                "palabras_clave": [],
                            },
                            {
                                "tipo": "subcaso",
                                "clave": "NC-4.1.2",
                                "titulo": "Malnutricion relacionada a enfermedad o condicion cronica",
                                "palabras_clave": [],
                            },
                            {
                                "tipo": "subcaso",
                                "clave": "NC-4.1.3",
                                "titulo": "Malnutricion relacionada a enfermedad aguda o lesion",
                                "palabras_clave": [],
                            },
                            {
                                "tipo": "subcaso",
                                "clave": "NC-4.1.4",
                                "titulo": "Malnutricion pediatrica no relacionada a enfermedad",
                                "palabras_clave": [],
                            },
                            {
                                "tipo": "subcaso",
                                "clave": "NC-4.1.5",
                                "titulo": "Malnutricion pediatrica relacionada a enfermedad",
                                "palabras_clave": [],
                            },             
                        ]
                    },
                ]
                },
        ],
    },
    
    {
        "tipo": "tema",
        "clave": "NB",
        "titulo": "Conductual-ambiental",
        "descripcion": "Problemas/hallazgos nutricios identificados que se relacionan con conocimientos, actitudes/creencias, ambiente fisico, acceso a alimentos o seguridad alimentaria",  
        "palabras_clave": [],
        "contenido":[
                {
                "tipo": "subtema",
                "clave": "NB-1",
                "titulo": "Conocimiento y creencias",
                "descripcion": "Conocimiento y creencias actuales relatadas, observadas o documentadas",
                "palabras_clave" : [],
                "contenido": [
                    {
                        "tipo": "caso",
                        "clave": "NB-1.1",
                        "titulo": "Deficit de conocimiento relacionados con alimentos y nutricion",
                        "palabras_clave": [],
                    },
                    {
                        "tipo": "caso",
                        "clave": "NB-1.2",
                        "titulo": "Creencias/actitudes infundadas sobre alimentos y temas relacionados con la nutricion",
                        "palabras_clave": [],
                    },
                    {
                        "tipo": "caso",
                        "clave": "NB-1.3",
                        "titulo": "No estar preparado para cambios en la dieta/estilo de vida",
                        "palabras_clave": [],
                    },
                    {
                        "tipo": "caso",
                        "clave": "NB-1.4",
                        "titulo": "Deficit en el automonitoreo",
                        "palabras_clave": [],
                    },
                    {
                        "tipo": "caso",
                        "clave": "NB-1.5",
                        "titulo": "Patron de alimentacion desordenado",
                        "palabras_clave": [],
                    },
                    {
                        "tipo": "caso",
                        "clave": "NB-1.6",
                        "titulo": "Apego limitado a las recomendaciones relacionadas con la nutricion",
                        "palabras_clave": [],
                    },
                    {
                        "tipo": "caso",
                        "clave": "NB-1.7",
                        "titulo": "Elecciones no desables de alimentos",
                        "palabras_clave": [],
                    },
                ]
                },
                
                {
                "tipo": "subtema",
                "clave": "NB-2",
                "titulo": "Actividad fisica y funcionalidad",
                "descripcion": "Actividad fisica actual, autocuidado, y problemas de calidad de vida relatados, observados o documentados",
                "contenido": [
                    {
                        "tipo": "caso",
                        "clave": "NB-2.1",
                        "titulo": "Inactividad fisica",
                        "palabras_clave": [],
                    },
                    {
                        "tipo": "caso",
                        "clave": "NB-2.2",
                        "titulo": "Actividad fisica excesiva",
                        "palabras_clave": [],
                    },
                    {
                        "tipo": "caso",
                        "clave": "NB-2.3",
                        "titulo": "Incapacidad para el autocuidado",
                        "palabras_clave": [],
                    },
                    {
                        "tipo": "caso",
                        "clave": "NB-2.4",
                        "titulo": "Incapacidad para preparar alimentos/comidas",
                        "palabras_clave": [],
                    },
                    {
                        "tipo": "caso",
                        "clave": "NB-2.5",
                        "titulo": "Precaria calidad de vida nutricia",
                        "palabras_clave": [],
                    },
                    {
                        "tipo": "caso",
                        "clave": "NB-2.6",
                        "titulo": "Dificultad para autoalimentarse",
                        "palabras_clave": [],
                    }
                ]
                },
                
                {
                "tipo": "subtema",
                "clave": "NB-3",
                "titulo": "Seguridad alimentaria y acceso",
                "descripcion": "Problemas actuales con seguridad alimentaria o acceso a alimentos, agua o suministros relacionados con la nutricion",
                "palabras_clave" : [],
                "contenido": [
                    {
                        "tipo": "caso",
                        "clave": "NB-3.1",
                        "titulo": "Ingestion de alimentos no seguros",
                        "palabras_clave": [],
                    },
                    {
                        "tipo": "caso",
                        "clave": "NB-3.2",
                        "titulo": "Acceso limitado a alimentos",
                        "palabras_clave": [],
                    },
                    {
                        "tipo": "caso",
                        "clave": "NB-3.3",
                        "titulo": "Acceso limitado a suministros relacionados con la nutricion",
                        "palabras_clave": [],
                    },
                    {
                        "tipo": "caso",
                        "clave": "NB-3.4",
                        "titulo": "Acceso limitado a agua potable",
                        "palabras_clave": [],
                    },
                ]
                }
        ]
    },
    
    {
        "tipo": "tema",
        "clave": "NO",
        "titulo": "Otros",
        "descripcion": "Hallazgos nutricios que no son clasificados como problemas de ingestion, clinicos o conductual-ambiental",  
        "palabras_clave": [],
        "contenido":[
                {
                "tipo": "subtema",
                "clave": "NO-1",
                "titulo": "Otros",
                "descripcion": "Sin diagnostico nutricio en este momento",
                "contenido": []
                }
        ]
    },
]