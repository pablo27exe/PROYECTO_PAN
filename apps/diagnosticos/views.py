# apps/diagnosticos/views.py

from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
import json
import re

from .services.extractor_datos import ExtractorDatos
from .services.motor_reglas import MotorReglas
from .models import Paciente, Conversacion, Mensaje, Nutriologo
from .services.hibrido import SistemaHibrido

from django.contrib.auth.models import User


def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('chat')
        else:
            messages.error(request, 'Usuario o contraseña incorrectos')
    return render(request, 'diagnosticos/auth/login.html')


def logout_view(request):
    logout(request)
    return redirect('login')


@login_required(login_url='login')
def chat_view(request):
    return render(request, 'diagnosticos/chat/chat.html')


def _tokenizar_texto(texto: str) -> list:
    """Tokeniza el texto eliminando stopwords y palabras cortas"""
    stopwords = {
        'el', 'la', 'los', 'las', 'un', 'una', 'unos', 'unas',
        'de', 'del', 'al', 'en', 'con', 'por', 'para', 'que',
        'se', 'su', 'sus', 'es', 'son', 'fue', 'era', 'muy',
        'pero', 'como', 'hay', 'este', 'esta', 'lo', 'ante',
        'mas', 'nos', 'les', 'bajo', 'tras', 'via'
    }
    texto_norm = texto.lower()
    for acento, base in [('á','a'),('é','e'),('í','i'),('ó','o'),('ú','u')]:
        texto_norm = texto_norm.replace(acento, base)
    return [
        t for t in re.findall(r'\b[a-z]{4,}\b', texto_norm)
        if t not in stopwords
    ]


@login_required
@require_http_methods(["POST"])
def procesar_mensaje(request):
    """
    Endpoint para procesar mensajes del chat.
    Recibe: { "mensaje": "texto", "paciente_id": 1, "conversacion_id": 1 }
    Devuelve: { "exito": true, "diagnosticos": [...], "descarte": {...}, .. }
    """
    try:
        data = json.loads(request.body)
        mensaje_texto   = data.get('mensaje', '')
        conversacion_id = data.get('conversacion_id')

        
        #Manejar confirmación de ambigüedad desde el cliente
        confirmar_ambiguedad = data.get('confirmar_ambiguedad', False)
        tentativos_confirmados = data.get('tentativos_confirmados', [])

        # Si es confirmación de ambigüedad y hay tentativos, usarlos directamente
        if confirmar_ambiguedad and tentativos_confirmados:
            print(f"=== CONFIRMACIÓN DE AMBIGÜEDAD ===")
            print(f"Usando {len(tentativos_confirmados)} tentativos del cliente")
            
            # Mapear puntuaciones UI
            motor_temp = MotorReglas()
            for d in tentativos_confirmados:
                if 'puntuacion_ui' not in d:
                    d['puntuacion_ui'] = motor_temp._mapear_puntuacion_ui(d.get('puntuacion', 0))
            
            
            # Guardar mensaje del nutriólogo en BD
            if conversacion_id:
                Mensaje.objects.create(
                    conversacion_id=conversacion_id,
                    rol='nutriologo',
                    texto=mensaje_texto,
                    palabras_extraidas=[]
                )
                print(f"Mensaje guardado en conversación {conversacion_id}")
            
            # Guardar respuesta del sistema en BD
            if conversacion_id and tentativos_confirmados:
                mejor = tentativos_confirmados[0]
                texto_respuesta = (
                    f"{mejor.get('clave', '')} — {mejor.get('titulo', '')} "
                    f"({mejor.get('puntuacion_ui', 0)}%)"
                )
                Mensaje.objects.create(
                    conversacion_id=conversacion_id,
                    rol='sistema',
                    texto=texto_respuesta,
                    palabras_extraidas=tentativos_confirmados
                )
            
            # Respuesta directa con los tentativos
            respuesta = {
                'exito': True,
                'descarte': None,
                'ambiguedad': None,
                'diagnosticos': tentativos_confirmados[:3],
                'prediccion_red': None,
                'fuente': 'motor',
                'conversacion_id': conversacion_id,
                'pedir_mas_info': False,
                'datos_extraidos': {'parametros': {}, 'sintomas': []}
            }
            return JsonResponse(respuesta)

        print(f"Mensaje: {mensaje_texto}")
        print(f"Conversacion ID: {conversacion_id}")

        # 1 Extraer datos estructurados
        extractor = ExtractorDatos()
        extraccion = extractor.extraer(mensaje_texto)

        print(f"Parámetros clínicos: {list(extraccion.parametros_clinicos.keys())}")
        print(f"Síntomas: {[s.termino for s in extraccion.sintomas]}")
        print(f"Palabras clave extractor: {extraccion.palabras_clave}")

        # 2 Construir lista de palabras para el motor
        palabras = list(extraccion.palabras_clave)
        for sintoma in extraccion.sintomas:
            palabras.append(sintoma.termino)

        # Incluir tokens del texto original
        tokens_texto = _tokenizar_texto(mensaje_texto)
        palabras.extend(tokens_texto)

        # Eliminar duplicados preservando orden
        palabras = list(dict.fromkeys(palabras))

        print(f"Palabras para diagnóstico: {palabras}")

        # 3 Ejecutar sistema híbrido (motor + red neuronal)
        hibrido = SistemaHibrido()
        resultado = hibrido.diagnosticar(palabras, texto_original=mensaje_texto)

        # 4 Extraer campos del resultado
        es_descarte = resultado.get('es_descarte', False)
        es_ambiguo = resultado.get('es_ambiguo', False)
        
        descarte = resultado.get('descarte')
        ambiguedad = resultado.get('ambiguedad')
        diagnosticos_validos = resultado.get('diagnosticos', [])
        prediccion_red = resultado.get('prediccion')
        fuente = resultado.get('fuente', 'motor_reglas')
        
        # Si es ambigüedad, serializar los tentativos para el cliente
        tentativos_serializados = []
        if es_ambiguo and ambiguedad:
            tentativos = ambiguedad.get('diagnosticos_tentativos', [])
            # Mapear puntuaciones UI para los tentativos
            motor_temp = hibrido.motor
            for t in tentativos:
                if 'puntuacion_ui' not in t:
                    t['puntuacion_ui'] = motor_temp._mapear_puntuacion_ui(t.get('puntuacion', 0))
            tentativos_serializados = tentativos

        # 5 Guardar mensaje del nutriólogo en BD
        if conversacion_id:
            Mensaje.objects.create(
                conversacion_id=conversacion_id,
                rol='nutriologo',
                texto=mensaje_texto,
                palabras_extraidas=palabras
            )
            print(f"Mensaje guardado en conversación {conversacion_id}")

        # 6 Preparar respuesta
        respuesta = {
            'exito': True,
            'datos_extraidos': {
                'parametros': {
                    k: {
                        'valor': v.valor,
                        'unidad': v.unidad,
                        'contexto': v.contexto
                    }
                    for k, v in extraccion.parametros_clinicos.items()
                },
                'sintomas': [
                    {'termino': s.termino, 'categoria': s.categoria}
                    for s in extraccion.sintomas
                ]
            },
            'descarte': descarte,
            'ambiguedad': ambiguedad,
            'diagnosticos': diagnosticos_validos,
            'prediccion_red': prediccion_red,
            'fuente': fuente,
            'conversacion_id': conversacion_id,
            'pedir_mas_info': not diagnosticos_validos and not prediccion_red and not es_descarte and not es_ambiguo,
            '_tentativos_cache': tentativos_serializados
        }

        # 7 Guardar respuesta del sistema en BD
        if conversacion_id:
            if es_descarte and descarte:
                texto_respuesta = (
                    f"⚠️ Factor no nutricional: '{descarte.get('termino', '')}' "
                    f"{descarte.get('justificacion', '')}"
                )
                palabras_extraidas_guardar = []  # Vacío para descarte
                
            elif es_ambiguo and ambiguedad:
                texto_respuesta = ambiguedad.get('mensaje', 'Ambigüedad detectada.')
                palabras_extraidas_guardar = []  # Vacío para ambigüedad
                
            elif diagnosticos_validos:
                mejor = diagnosticos_validos[0]
                texto_respuesta = (
                    f"{mejor.get('clave', '')} — {mejor.get('titulo', '')} "
                    f"({mejor.get('puntuacion_ui', 0)}%)"
                )
                palabras_extraidas_guardar = diagnosticos_validos  # Array de objetos
                
            elif prediccion_red:
                texto_respuesta = (
                    f"🧠 Red neuronal sugiere: {prediccion_red.get('clave', '')} — "
                    f"{prediccion_red.get('titulo', '')} ({prediccion_red.get('confianza_ui', 0)}%)"
                )
                palabras_extraidas_guardar = [prediccion_red]  # Array con un objeto
                
            else:
                texto_respuesta = "No se encontraron diagnósticos con la información proporcionada Por favor, proporciona más detalles como glucosa, IMC, síntomas específicos (sed, cansancio, cambios de peso) o hábitos alimentarios."
                palabras_extraidas_guardar = []

            Mensaje.objects.create(
                conversacion_id=conversacion_id,
                rol='sistema',
                texto=texto_respuesta,
                palabras_extraidas=palabras_extraidas_guardar
            )
            print(f"Respuesta del sistema guardada con palabras_extraidas: {len(palabras_extraidas_guardar)} elementos")

        return JsonResponse(respuesta)

    except Exception as e:
        import traceback
        print(f"ERROR: {str(e)}")
        traceback.print_exc()
        return JsonResponse({'exito': False, 'error': str(e)}, status=500)


@login_required
@require_http_methods(["POST"])
def confirmar_diagnostico(request):
    """
    Registra un diagnóstico confirmado por el nutriólogo.
    Dispara el aprendizaje incremental de la red neuronal.
    """
    try:
        data = json.loads(request.body)
        texto_original = data.get('texto_original', '')
        clave_diagnostico = data.get('clave_diagnostico', '')
        conversacion_id = data.get('conversacion_id')
        paciente_id = data.get('paciente_id')

        if not clave_diagnostico:
            return JsonResponse({'exito': False, 'error': 'clave_diagnostico requerido'}, status=400)

        try:
            nutriologo = Nutriologo.objects.get(username=request.user.username)
            nutriologo_id = nutriologo.id
        except Nutriologo.DoesNotExist:
            nutriologo_id = None

        hibrido = SistemaHibrido()
        exito = hibrido.confirmar_diagnostico(
            texto_original=texto_original,
            clave_diagnostico=clave_diagnostico,
            conversacion_id=conversacion_id,
            paciente_id=paciente_id,
            nutriologo_id=nutriologo_id
        )

        return JsonResponse({'exito': exito})

    except Exception as e:
        import traceback
        traceback.print_exc()
        return JsonResponse({'exito': False, 'error': str(e)}, status=500)


@login_required
@require_http_methods(["POST"])
def rechazar_diagnostico(request):
    """Registra un diagnóstico rechazado (solo trazabilidad, no entrena)."""
    try:
        data = json.loads(request.body)
        texto_original = data.get('texto_original', '')
        clave_diagnostico = data.get('clave_diagnostico', '')
        conversacion_id = data.get('conversacion_id')

        hibrido = SistemaHibrido()
        exito = hibrido.rechazar_diagnostico(
            texto_original=texto_original,
            clave_diagnostico=clave_diagnostico,
            conversacion_id=conversacion_id
        )

        return JsonResponse({'exito': exito})

    except Exception as e:
        return JsonResponse({'exito': False, 'error': str(e)}, status=500)


@login_required
@require_http_methods(["POST"])
def iniciar_conversacion(request):
    """Inicia una nueva conversación para un paciente"""
    try:
        data = json.loads(request.body)
        paciente_nombre = data.get('paciente_nombre', '').strip()

        if not paciente_nombre:
            return JsonResponse({'exito': False, 'error': 'Nombre de paciente requerido'}, status=400)

        nutriologo, _ = Nutriologo.objects.get_or_create(
            username=request.user.username,
            defaults={
                'email': request.user.email or '',
                'nombre': request.user.username
            }
        )

        paciente, created = Paciente.objects.get_or_create(
            nombre=paciente_nombre,
            defaults={'nutriologo': nutriologo}
        )

        if not created and paciente.nutriologo is None:
            paciente.nutriologo = nutriologo
            paciente.save()

        conversacion = Conversacion.objects.create(
            paciente=paciente,
            estado='activa'
        )

        mensaje_bienvenida = (
            f"👋 ¡Hola! He iniciado la consulta para {paciente_nombre}.\n\n"
            f"Cuéntame sobre los síntomas, hábitos o resultados de laboratorio del paciente."
        )

        Mensaje.objects.create(
            conversacion=conversacion,
            rol='sistema',
            texto=mensaje_bienvenida
        )

        return JsonResponse({
            'exito': True,
            'conversacion_id': conversacion.id,
            'paciente_id': paciente.id,
            'paciente_nombre': paciente.nombre,
            'mensaje_bienvenida': mensaje_bienvenida
        })

    except Exception as e:
        import traceback
        traceback.print_exc()
        return JsonResponse({'exito': False, 'error': str(e)}, status=500)


@login_required
@require_http_methods(["GET"])
def obtener_conversacion(request, conversacion_id):
    """Obtiene el historial de una conversación"""
    try:
        conversacion = Conversacion.objects.get(id=conversacion_id)
        mensajes = Mensaje.objects.filter(
            conversacion=conversacion
        ).order_by('timestamp')

        historial = [
            {
                'rol': m.rol,
                'texto': m.texto,
                'timestamp': m.timestamp.isoformat(),
                'palabras_extraidas': m.palabras_extraidas  # ← AGREGAR ESTA LÍNEA
            }
            for m in mensajes
        ]

        return JsonResponse({
            'exito': True,
            'conversacion_id': conversacion.id,
            'paciente_id': conversacion.paciente.id,
            'paciente_nombre': conversacion.paciente.nombre,
            'estado': conversacion.estado,
            'historial': historial
        })

    except Conversacion.DoesNotExist:
        return JsonResponse({'exito': False, 'error': 'Conversación no encontrada'}, status=404)
    except Exception as e:
        return JsonResponse({'exito': False, 'error': str(e)}, status=500)


@login_required
@require_http_methods(["GET"])
def mis_conversaciones(request):
    """
    Devuelve las conversaciones activas del nutriólogo autenticado
    """
    try:
        nutriologo = Nutriologo.objects.get(username=request.user.username)
        
        conversaciones = Conversacion.objects.filter(
            paciente__nutriologo=nutriologo,
            estado='activa'
        ).select_related('paciente').order_by('-fecha_ultimo_mensaje')
        
        resultados = []
        for conv in conversaciones:
            resultados.append({
                'conversacion_id': conv.id,
                'paciente_id': conv.paciente.id,
                'paciente_nombre': conv.paciente.nombre,
                'fecha_ultimo_mensaje': conv.fecha_ultimo_mensaje.isoformat() if conv.fecha_ultimo_mensaje else None,
                'estado': conv.estado
            })
        
        return JsonResponse({
            'exito': True,
            'conversaciones': resultados
        })
        
    except Nutriologo.DoesNotExist:
        return JsonResponse({
            'exito': False, 
            'error': 'Nutriólogo no encontrado'
        }, status=404)
    except Exception as e:
        return JsonResponse({
            'exito': False, 
            'error': str(e)
        }, status=500)


@login_required
@require_http_methods(["DELETE"])
def eliminar_conversacion(request, conversacion_id):
    """Elimina una conversación"""
    try:
        nutriologo = Nutriologo.objects.get(username=request.user.username)
        
        conversacion = Conversacion.objects.get(
            id=conversacion_id,
            paciente__nutriologo=nutriologo
        )
        
        conversacion.delete()
        
        return JsonResponse({'exito': True})
        
    except Conversacion.DoesNotExist:
        return JsonResponse({'exito': False, 'error': 'Conversación no encontrada'}, status=404)
    except Exception as e:
        return JsonResponse({'exito': False, 'error': str(e)}, status=500)


def registro_view(request):
    """Vista de registro de nuevos nutriólogos"""
    
    if request.user.is_authenticated:
        return redirect('chat')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        password2 = request.POST.get('password2')
        
        errores = []
        
        if not username:
            errores.append('El nombre de usuario es obligatorio')
        elif User.objects.filter(username=username).exists():
            errores.append('El nombre de usuario ya está en uso')
        
        if email and User.objects.filter(email=email).exists():
            errores.append('El correo electrónico ya está registrado')
        
        if not password:
            errores.append('La contraseña es obligatoria')
        elif len(password) < 6:
            errores.append('La contraseña debe tener al menos 6 caracteres')
        
        if password != password2:
            errores.append('Las contraseñas no coinciden')
        
        if not errores:
            user = User.objects.create_user(
                username=username,
                email=email,
                password=password
            )
            
            Nutriologo.objects.create(
                username=username,
                email=email or '',
                nombre=username
            )
            
            login(request, user)
            return redirect('chat')
        
        return render(request, 'diagnosticos/auth/registro.html', {'errores': errores, 'datos': request.POST})
    
    return render(request, 'diagnosticos/auth/registro.html')