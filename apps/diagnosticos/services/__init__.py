# apps/diagnosticos/services/__init__.py

from .extractor_datos import ExtractorDatos, extraer_datos, ResultadoExtraccion

__all__ = [
    'ExtractorDatos',
    'extraer_datos', 
    'ResultadoExtraccion'
]