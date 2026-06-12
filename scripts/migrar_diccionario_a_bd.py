import os
import sys
import django

from pathlib import Path

#Configuracion de Django

sys.path.append(str(Path(__file__).resolve().parent.parent))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings.development')

django.setup()

#Importar modelos django
from django.db import transaction
from apps.diagnosticos.models import (
    Tema, Subtema, Caso, Subcaso, Punto,
    PuntosPalabrasClave
)

# =====================================================
# IMPORTAR EL DICCIONARIO DESDE Terminologia_PAN.py
# =====================================================

#agregar la carpeta de recursos al path
data_path = Path(__file__).resolve().parent.parent / 'recursos'
sys.path.insert(0, str(data_path))

#importar el diccionario
from recursos.Terminologia_PAN import PAN

print(f'Diccionario cargado: {len(PAN)} temas encontrados')

# =====================================================
# FUNCIONES DE MIGRACIÓN
# =====================================================

def limpiar_bd():
    """Elimina todos los datos existentes"""
    print('Eliminando existentes')
    PuntosPalabrasClave.objects.all().delete()
    Punto.objects.all().delete()
    Subcaso.objects.all().delete()
    Caso.objects.all().delete()
    Subtema.objects.all().delete()
    Tema.objects.all().delete()
    print("Datos eliminados")
    
@transaction.atomic
def migrar_tema(tema_data):
    """Migra un tema y todo su contenido"""
    
    print(f"\nMigrando tema: {tema_data['clave']} - {tema_data['titulo']}")
    
    tema = Tema.objects.create(
        clave=tema_data['clave'],
        titulo=tema_data['titulo'],
        descripcion=tema_data.get('descripcion', ''),
        palabras_clave=tema_data.get('palabras_clave', []),
        orden=tema_data.get('orden', 0)
    )
    
    # Migrar subtemas
    for subtema_data in tema_data.get('contenido', []):
        migrar_subtema(subtema_data, tema)
    
    return tema

def migrar_subtema(subtema_data, tema):
    """Migra un subtema y su contenido"""
    
    print(f"  ├── Subtema: {subtema_data['clave']} - {subtema_data['titulo']}")
    
    subtema = Subtema.objects.create(
        tema=tema,
        clave=subtema_data['clave'],
        titulo=subtema_data['titulo'],
        descripcion=subtema_data.get('descripcion', ''),
        palabras_clave=subtema_data.get('palabras_clave', []),
        orden=subtema_data.get('orden', 0)
    )
    
    # Migrar casos
    for caso_data in subtema_data.get('contenido', []):
        migrar_caso(caso_data, subtema)

def migrar_caso(caso_data, subtema):
    """Migra un caso y su contenido"""
    
    tiene_subcasos = bool(caso_data.get('contenido'))
    
    print(f"  │   ├── Caso: {caso_data['clave']} - {caso_data['titulo'][:50]}...")
    
    caso = Caso.objects.create(
        subtema=subtema,
        clave=caso_data['clave'],
        titulo=caso_data['titulo'],
        palabras_clave=caso_data.get('palabras_clave', []),
        tiene_subcasos=tiene_subcasos,
        orden=caso_data.get('orden', 0)
    )
    
    # Migrar subcasos (si existen)
    for subcaso_data in caso_data.get('contenido', []):
        migrar_subcaso(subcaso_data, caso)

def migrar_subcaso(subcaso_data, caso):
    """Migra un subcaso y su contenido"""
    
    tiene_puntos = bool(subcaso_data.get('contenido'))
    
    titulo = subcaso_data.get('titulo', '')
    if not titulo:
        titulo = subcaso_data.get('Nombre', '')
    
    print(f"  │   │   ├── Subcaso: {subcaso_data['clave']} - {titulo[:40]}...")
    
    subcaso = Subcaso.objects.create(
        caso=caso,
        clave=subcaso_data['clave'],
        titulo=titulo,
        palabras_clave=subcaso_data.get('palabras_clave', []),
        tiene_puntos=tiene_puntos,
        orden=subcaso_data.get('orden', 0)
    )
    
    # Migrar puntos (si existen)
    for punto_data in subcaso_data.get('contenido', []):
        migrar_punto(punto_data, subcaso)

def migrar_punto(punto_data, subcaso):
    """Migra un punto (nivel más específico)"""
    
    titulo = punto_data.get('Nombre', punto_data.get('titulo', ''))
    
    print(f"  │   │   │   ├── Punto: {punto_data['clave']} - {titulo}")
    
    punto = Punto.objects.create(
        subcaso=subcaso,
        clave=punto_data['clave'],
        titulo=titulo,
        descripcion=punto_data.get('descripcion', ''),
        orden=punto_data.get('orden', 0)
    )
    
    # Palabras clave del punto
    palabras = punto_data.get('palabras_clave', [])
    for palabra in palabras:
        PuntosPalabrasClave.objects.create(
            punto=punto,
            termino=palabra
        )

# =====================================================
# VERIFICACIÓN DE INTEGRIDAD
# =====================================================

def verificar_integridad():
    """Verifica que los datos se migraron correctamente"""
    
    print("\n" + "=" * 50)
    print("VERIFICACIÓN DE INTEGRIDAD")
    print("=" * 50)
    
    temas_count = Tema.objects.count()
    subtemas_count = Subtema.objects.count()
    casos_count = Caso.objects.count()
    subcasos_count = Subcaso.objects.count()
    puntos_count = Punto.objects.count()
    
    print(f"Temas: {temas_count} (esperado: 4)")
    print(f"Subtemas: {subtemas_count}")
    print(f"Casos: {casos_count}")
    print(f"Subcasos: {subcasos_count}")
    print(f"Puntos: {puntos_count}")
    
    # Mostrar estructura
    print("\n ESTRUCTURA MIGRADA:")
    for tema in Tema.objects.all():
        subtemas_count = tema.subtemas.count()
        print(f"\{tema.clave} - {tema.titulo} ({subtemas_count} subtemas)")
        for subtema in tema.subtemas.all():
            casos_count = subtema.casos.count()
            print(f"{subtema.clave} - {subtema.titulo} ({casos_count} casos)")
            for caso in subtema.casos.all()[:2]:
                print(f"{caso.clave} - {caso.titulo[:50]}")
            if subtema.casos.count() > 2:
                print(f"    ... y {subtema.casos.count() - 2} casos más")

# =====================================================
# EJECUCIÓN PRINCIPAL
# =====================================================

def main():
    print("=" * 50)
    print("MIGRACIÓN DEL DICCIONARIO PAN A POSTGRESQL")
    print("=" * 50)
    print(f"\nDiccionario cargado desde: recursos/Terminologia_PAN.py")
    print(f"Temas encontrados: {len(PAN)}")
    
    # Mostrar temas encontrados
    for tema in PAN:
        print(f"   - {tema['clave']}: {tema['titulo']}")
    
    # Preguntar si limpiar datos existentes
    respuesta = input("\n¿Eliminar datos existentes antes de migrar? (s/n): ")
    if respuesta.lower() == 's':
        limpiar_bd()
    
    print("\nIniciando migración...")
    
    # Contadores
    total_temas = 0
    total_subtemas = 0
    total_casos = 0
    
    # Migrar cada tema
    for tema_data in PAN:
        migrar_tema(tema_data)
        total_temas += 1
    
    # Verificar resultados
    verificar_integridad()
    
    print("\n" + "=" * 50)
    print("MIGRACIÓN COMPLETADA EXITOSAMENTE")
    print("=" * 50)

if __name__ == "__main__":
    main()