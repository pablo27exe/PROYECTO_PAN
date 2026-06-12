# apps/diagnosticos/services/hibrido.py

from typing import List, Dict, Optional
from .motor_reglas import MotorReglas
from .red_neuronal import RedNeuronal

# Umbral mínimo del motor de reglas para considerarlo suficiente
# Si la puntuación está por debajo, se consulta la red neuronal
UMBRAL_MOTOR = 0.20


class SistemaHibrido:
    """
    Orquesta el flujo entre el motor de reglas y la red neuronal.

    Flujo:
        1. Motor de reglas evalúa el texto
        2. Si la puntuación supera UMBRAL_MOTOR → devolver resultado del motor
        3. Si no → consultar red neuronal
        4. Si la red supera su umbral → devolver resultado de la red
        5. Si ninguno da resultado → pedir más información

    Cuando el nutriólogo confirma o descarta un diagnóstico,
    el sistema registra el feedback para el aprendizaje incremental.
    """

    def __init__(self):
        self.motor        = MotorReglas()
        self.red_neuronal = RedNeuronal()

    
    def diagnosticar(
    self,
        palabras: List[str],
        texto_original: str = None,
        ignorar_ambiguedad: bool = False
    ) -> Dict:
        """
        Punto de entrada principal del sistema híbrido.

        Args:
            palabras: Lista de palabras clave extraídas
            texto_original: Texto completo original (para la red neuronal)
            ignorar_ambiguedad: Si se debe ignorar la verificación de ambigüedad
        """
        # Usar texto_original si está disponible, sino unir las palabras
        texto = texto_original if texto_original else " ".join(palabras)

        # ── PASO 1: Motor de reglas ──────────────────────────────
        resultados_motor = self.motor.diagnosticar(palabras, ignorar_ambiguedad)

        # Descarte o ambigüedad — el motor los maneja directamente
        if resultados_motor and len(resultados_motor) > 0:
            primer = resultados_motor[0]
            if primer.get('descartado'):
                return {
                    'fuente':         'motor',
                    'descarte':       primer,
                    'ambiguedad':     None,
                    'diagnosticos':   [],
                    'prediccion':     None,
                    'pedir_mas_info': False
                }
            if primer.get('ambiguo'):
                return {
                    'fuente':         'motor',
                    'descarte':       None,
                    'ambiguedad':     primer,
                    'diagnosticos':   [],
                    'prediccion':     None,
                    'pedir_mas_info': False
                }

        # Evaluar si el motor encontró algo con puntuación suficiente
        motor_exitoso = False
        mejor_puntuacion = 0.0
        
        if resultados_motor and len(resultados_motor) > 0:
            mejor_puntuacion = resultados_motor[0].get('puntuacion', 0)
            motor_exitoso = mejor_puntuacion >= UMBRAL_MOTOR

        if motor_exitoso:
            # Mapear puntuaciones a escala UI
            for d in resultados_motor:
                d['puntuacion_ui'] = self.motor._mapear_puntuacion_ui(d['puntuacion'])

            return {
                'fuente':         'motor',
                'descarte':       None,
                'ambiguedad':     None,
                'diagnosticos':   resultados_motor[:3],
                'prediccion':     None,
                'pedir_mas_info': False
            }

        # ── PASO 2: Red neuronal (fallback) ──────────────────────
        if resultados_motor and len(resultados_motor) > 0:
            print(f"[Híbrido] Motor insuficiente (mejor: "
                f"{mejor_puntuacion:.3f} < {UMBRAL_MOTOR}). "
                f"Consultando red neuronal...")
        else:
            print(f"[Híbrido] Motor no encontró resultados. Consultando red neuronal...")

        prediccion = self.red_neuronal.predecir(texto)

        if prediccion and not prediccion.get('ambiguo'):
            # Enriquecer la predicción con información del caso desde BD
            prediccion = self._enriquecer_prediccion(prediccion)
            return {
                'fuente':         'red_neuronal',
                'descarte':       None,
                'ambiguedad':     None,
                'diagnosticos':   resultados_motor[:2] if resultados_motor else [],
                'prediccion':     prediccion,
                'pedir_mas_info': False
            }

        # ── PASO 3: Ninguno dio resultado ────────────────────────
        return {
            'fuente':         'ninguno',
            'descarte':       None,
            'ambiguedad':     None,
            'diagnosticos':   resultados_motor[:2] if resultados_motor else [],
            'prediccion':     None,
            'pedir_mas_info': True
        }

    def confirmar_diagnostico(
        self,
        texto_original: str,
        clave_diagnostico: str,
        conversacion_id: Optional[int] = None,
        paciente_id: Optional[int] = None,
        nutriologo_id: Optional[int] = None
    ) -> bool:
        """
        Registra un diagnóstico confirmado por el nutriólogo.
        - Guarda en ConsultaHistorica para trazabilidad
        - Envía el ejemplo a la red neuronal para aprendizaje
        """
        try:
            self._guardar_consulta_historica(
                texto_original, clave_diagnostico,
                confirmado=True,
                conversacion_id=conversacion_id,
                paciente_id=paciente_id,
                nutriologo_id=nutriologo_id
            )
            self.red_neuronal.aprender(texto_original, clave_diagnostico)
            print(f"[Híbrido] Diagnóstico '{clave_diagnostico}' confirmado y aprendido.")
            return True
        except Exception as e:
            print(f"[Híbrido] Error al confirmar: {e}")
            return False

    def rechazar_diagnostico(
        self,
        texto_original: str,
        clave_diagnostico: str,
        conversacion_id: Optional[int] = None
    ) -> bool:
        """
        Registra un diagnóstico rechazado.
        No se usa para entrenar — solo para trazabilidad y métricas.
        """
        try:
            self._guardar_consulta_historica(
                texto_original, clave_diagnostico,
                confirmado=False,
                conversacion_id=conversacion_id
            )
            print(f"[Híbrido] Diagnóstico '{clave_diagnostico}' rechazado (no se usa para entrenamiento).")
            return True
        except Exception as e:
            print(f"[Híbrido] Error al rechazar: {e}")
            return False

    # ─────────────────────────────────────────────────────
    # MÉTODOS INTERNOS
    # ─────────────────────────────────────────────────────

    def _enriquecer_prediccion(self, prediccion: Dict) -> Dict:
        """
        Agrega información del caso (título, subtema, tema) a la predicción
        de la red neuronal para que la UI pueda mostrarla igual que
        un resultado del motor.
        """
        from ..models import Caso
        try:
            caso = Caso.objects.select_related(
                'subtema__tema'
            ).filter(clave=prediccion['clave']).first()

            if caso:
                prediccion.update({
                    'titulo':        caso.titulo,
                    'nivel':         'caso',
                    'subtema_clave': caso.subtema.clave,
                    'subtema_titulo': caso.subtema.titulo,
                    'tema_clave':    caso.subtema.tema.clave,
                    'tema_titulo':   caso.subtema.tema.titulo,
                    'contexto_jerarquico': {
                        'subtema_clave':  caso.subtema.clave,
                        'subtema_titulo': caso.subtema.titulo,
                        'tema_clave':     caso.subtema.tema.clave,
                        'tema_titulo':    caso.subtema.tema.titulo,
                    }
                })
        except Exception as e:
            print(f"[Híbrido] No se pudo enriquecer predicción: {e}")
        return prediccion

    def _guardar_consulta_historica(
        self,
        texto: str,
        clave_diagnostico: str,
        confirmado: bool,
        conversacion_id: Optional[int] = None,
        paciente_id: Optional[int] = None,
        nutriologo_id: Optional[int] = None
    ):
        from ..models import ConsultaHistorica, Caso, Paciente, Nutriologo
        try:
            caso       = Caso.objects.filter(clave=clave_diagnostico).first()
            paciente   = Paciente.objects.filter(id=paciente_id).first()   if paciente_id   else None
            nutriologo = Nutriologo.objects.filter(id=nutriologo_id).first() if nutriologo_id else None

            ConsultaHistorica.objects.create(
                nutriologo=nutriologo,
                paciente=paciente,
                etiologia_ingresada=texto,
                caso_confirmado=caso if confirmado else None,
                feedback_util=confirmado
            )
        except Exception as e:
            print(f"[Híbrido] Error guardando ConsultaHistorica: {e}")