# Sistema de Diagnóstico Nutricional Asistido por IA

Sistema conversacional estilo DeepSeek/Claude para asistir a nutriólogos en el diagnóstico nutricional. Combina un sistema experto basado en reglas con una red neuronal para aprendizaje continuo de nuevos patrones y palabras clave.

## Características

- **Interfaz conversacional** estilo chat, similar a asistentes de IA modernos
- **Motor de diagnóstico híbrido**: Reglas expertas + Red neuronal
- **Historial por paciente**: Almacena conversaciones completas por nombre de paciente
- **Barra lateral** con listado de pacientes recientes
- **Aprendizaje continuo**: Incorpora nuevas palabras y patrones a través de confirmación del nutriólogo
- **API preparada** para migrar a React en el futuro

## Estructura del Proyecto
PAN/
├── api/ # Endpoints para futuro frontend React
├── apps/ # Aplicaciones Django
│ ├── chat/ # Interfaz conversacional principal
│ ├── diagnosticos/ # Lógica de diagnóstico (reglas + red neuronal)
│ └── usuarios/ # Autenticación y perfiles
├── config/ # Configuración del proyecto
├── data/ # Datos base (casos, reglas, palabras clave)
├── ml_models/ # Modelos entrenados (.pkl, .joblib)
├── scripts/ # Scripts utilitarios
└── logs/ # Logs del sistema


## Requisitos Previos

- Python 3.10 o superior
- PostgreSQL (recomendado) o SQLite para desarrollo
- Git

##Tecnología usadas
-Backend: Django 5.0

-Base de Datos: PostgreSQL / SQLite

-Machine Learning: scikit-learn, TensorFlow (opcional)

-Frontend (actual): Django Templates + HTMX

-Frontend (futuro): React + Django REST Framework

-NLP: spaCy / Expresiones regulares para extracción de datos
