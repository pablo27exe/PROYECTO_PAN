# apps/diagnosticos/management/commands/entrenar_red.py

from django.core.management.base import BaseCommand
from apps.diagnosticos.services.red_neuronal import RedNeuronal
from apps.diagnosticos.models import ConsultaHistorica


class Command(BaseCommand):
    help = 'Entrena la red neuronal con historial confirmado o datos simulados'

    def add_arguments(self, parser):
        parser.add_argument(
            '--simular',
            action='store_true',
            help='Usar datos simulados si no hay historial suficiente'
        )
        parser.add_argument(
            '--sin-aumento',
            action='store_true',
            help='Desactivar aumento de datos'
        )
        parser.add_argument(
            '--sin-cv',
            action='store_true',
            help='Desactivar validación cruzada'
        )

    def handle(self, *args, **options):
        self.stdout.write('\n══════════════════════════════════════')
        self.stdout.write('  Entrenamiento de Red Neuronal PAN')
        self.stdout.write('══════════════════════════════════════\n')

        red = RedNeuronal()

        consultas = ConsultaHistorica.objects.filter(
            caso_confirmado__isnull=False,
            etiologia_ingresada__gt=''
        ).select_related('caso_confirmado')

        textos    = [c.etiologia_ingresada for c in consultas]
        etiquetas = [c.caso_confirmado.clave for c in consultas]

        self.stdout.write(f'Ejemplos en historial real: {len(textos)}')

        if len(textos) < 5 and options['simular']:
            self.stdout.write('Usando datos simulados...\n')
            textos_sim, etiquetas_sim = self._datos_simulados()
            textos    = textos    + textos_sim
            etiquetas = etiquetas + etiquetas_sim
            self.stdout.write(f'Total con simulados: {len(textos)} ejemplos')

        if len(textos) < 5:
            self.stdout.write(self.style.ERROR(
                f'\n✗ Insuficientes ejemplos ({len(textos)}). '
                f'Usa --simular para agregar datos de prueba.\n'
            ))
            return

        resultado = red.entrenar(
            textos,
            etiquetas,
            usar_aumento=not options['sin_aumento'],
            validacion_cruzada=not options['sin_cv']
        )

        if not resultado.get('exito'):
            self.stdout.write(self.style.ERROR(f"\n✗ Error: {resultado.get('error')}\n"))
            return

        # Resultados principales
        self.stdout.write(self.style.SUCCESS('\n✓ Entrenamiento exitoso\n'))
        self.stdout.write(f"  Ejemplos originales : {resultado['ejemplos_orig']}")
        self.stdout.write(f"  Ejemplos con aumento: {resultado['ejemplos_total']}")
        self.stdout.write(f"  Clases              : {len(resultado['clases'])}")
        self.stdout.write(f"  Accuracy            : {resultado['accuracy']}")
        self.stdout.write(f"  F1 macro            : {resultado['f1_macro']}")
        self.stdout.write(f"  F1 weighted         : {resultado['f1_weighted']}")

        # Validación cruzada
        cv = resultado.get('validacion_cruzada', {})
        if cv and 'f1_macro_mean' in cv:
            self.stdout.write('\n  ── Validación cruzada ──')
            self.stdout.write(f"  Folds               : {cv['n_folds']}")
            self.stdout.write(f"  F1 macro (media)    : {cv['f1_macro_mean']}")
            self.stdout.write(f"  F1 macro (std)      : {cv['f1_macro_std']}")
            self.stdout.write(f"  Accuracy (media)    : {cv['accuracy_mean']}")

            if cv.get('sobreajuste'):
                self.stdout.write(self.style.WARNING(
                    f"\n{cv['alerta']}\n"
                ))

        # Criterios de aceptación
        self.stdout.write('\n  ── Criterios de aceptación ──')
        f1_cv = cv.get('f1_macro_mean', resultado['f1_macro'])
        cumple_f1 = f1_cv >= 0.70

        criterios = [
            (cumple_f1,
             f"F1-score ≥ 0.70 (obtenido: {f1_cv})"),
            (not cv.get('sobreajuste', False),
             "Sin sobreajuste detectado"),
            (resultado['ejemplos_total'] > resultado['ejemplos_orig'],
             "Aumento de datos aplicado"),
            (len(resultado['clases']) >= 5,
             f"Clases entrenadas: {len(resultado['clases'])}"),
        ]

        for cumple, descripcion in criterios:
            icono = '✓' if cumple else '✗'
            estilo = self.style.SUCCESS if cumple else self.style.WARNING
            self.stdout.write(estilo(f"  {icono} {descripcion}"))

        self.stdout.write('\n══════════════════════════════════════\n')

    def _datos_simulados(self):
        """Retorna lista de textos y etiquetas simuladas para entrenamiento inicial"""
        datos = [

        ]
        
        # Separar textos y etiquetas
        textos = [d[1] for d in datos]
        etiquetas = [d[0] for d in datos]
        
        print(f"[DatosSimulados] Cargados {len(textos)} ejemplos, {len(set(etiquetas))} clases únicas")
        return textos, etiquetas