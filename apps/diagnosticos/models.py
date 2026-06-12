# apps/diagnosticos/models.py

from django.db import models

# =====================================================
# NIVEL 1: TEMAS
# =====================================================
class Tema(models.Model):
    clave = models.CharField(max_length=10, unique=True)
    titulo = models.CharField(max_length=100)
    descripcion = models.TextField(blank=True)
    palabras_clave = models.JSONField(default=list)
    orden = models.IntegerField(default=0)
    activo = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'temas'
        ordering = ['orden', 'clave']

    def __str__(self):
        return f"{self.clave} - {self.titulo}"

# =====================================================
# NIVEL 2: SUBTEMAS
# =====================================================
class Subtema(models.Model):
    tema = models.ForeignKey(Tema, on_delete=models.CASCADE, related_name='subtemas')
    clave = models.CharField(max_length=20)
    titulo = models.CharField(max_length=200)
    descripcion = models.TextField(blank=True)
    palabras_clave = models.JSONField(default=list)
    orden = models.IntegerField(default=0)
    activo = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'subtemas'
        unique_together = ['tema', 'clave']
        ordering = ['orden', 'clave']

    def __str__(self):
        return f"{self.clave} - {self.titulo}"

# =====================================================
# NIVEL 3: CASOS
# =====================================================
class Caso(models.Model):
    subtema = models.ForeignKey(Subtema, on_delete=models.CASCADE, related_name='casos')
    clave = models.CharField(max_length=20)
    titulo = models.CharField(max_length=200)
    palabras_clave = models.JSONField(default=list)
    tiene_subcasos = models.BooleanField(default=False)
    orden = models.IntegerField(default=0)
    activo = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'casos'
        unique_together = ['subtema', 'clave']
        ordering = ['orden', 'clave']

    def __str__(self):
        return f"{self.clave} - {self.titulo}"

# =====================================================
# NIVEL 4: SUBCASOS
# =====================================================
class Subcaso(models.Model):
    caso = models.ForeignKey(Caso, on_delete=models.CASCADE, related_name='subcasos')
    clave = models.CharField(max_length=30)
    titulo = models.CharField(max_length=200)
    palabras_clave = models.JSONField(default=list)
    tiene_puntos = models.BooleanField(default=False)
    orden = models.IntegerField(default=0)
    activo = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'subcasos'
        unique_together = ['caso', 'clave']
        ordering = ['orden', 'clave']

    def __str__(self):
        return f"{self.clave} - {self.titulo}"

# =====================================================
# NIVEL 5: PUNTOS
# =====================================================
class Punto(models.Model):
    subcaso = models.ForeignKey(Subcaso, on_delete=models.CASCADE, related_name='puntos')
    clave = models.CharField(max_length=40)
    titulo = models.CharField(max_length=100)
    descripcion = models.TextField(blank=True)
    orden = models.IntegerField(default=0)
    activo = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'puntos'
        unique_together = ['subcaso', 'clave']
        ordering = ['orden', 'clave']

    def __str__(self):
        return f"{self.clave} - {self.titulo}"

# =====================================================
# PALABRAS CLAVE PARA PUNTOS
# =====================================================
class PuntosPalabrasClave(models.Model):
    punto = models.ForeignKey(Punto, on_delete=models.CASCADE, related_name='palabras')
    termino = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'puntos_palabras_clave'
        unique_together = ['punto', 'termino']

    def __str__(self):
        return f"{self.punto.clave} - {self.termino}"

# =====================================================
# FACTORES DE DESCARTE
# =====================================================
class FactorDescarte(models.Model):
    categoria = models.CharField(max_length=50, unique=True)
    justificacion = models.TextField()
    activo = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'factores_descarte'

    def __str__(self):
        return self.categoria

class TerminoDescarte(models.Model):
    factor = models.ForeignKey(FactorDescarte, on_delete=models.CASCADE, related_name='terminos')
    termino = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'terminos_descarte'
        unique_together = ['factor', 'termino']

    def __str__(self):
        return self.termino

# =====================================================
# APRENDIZAJE (RED NEURONAL)
# =====================================================
class PalabraClaveAprendida(models.Model):
    caso = models.ForeignKey(Caso, on_delete=models.CASCADE, null=True, blank=True)
    subcaso = models.ForeignKey(Subcaso, on_delete=models.CASCADE, null=True, blank=True)
    punto = models.ForeignKey(Punto, on_delete=models.CASCADE, null=True, blank=True)
    termino = models.CharField(max_length=100)
    confianza = models.DecimalField(max_digits=3, decimal_places=2, default=0.50)
    fuente = models.CharField(max_length=50, default='neuronal')
    veces_confirmada = models.IntegerField(default=1)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'palabras_clave_aprendidas'

    def __str__(self):
        return f"{self.termino} (confianza: {self.confianza})"

# =====================================================
# CONFIGURACIÓN
# =====================================================
class PesosHeuristica(models.Model):
    nombre = models.CharField(max_length=50, unique=True)
    peso_tema = models.DecimalField(max_digits=3, decimal_places=2, default=0.08)
    peso_subtema = models.DecimalField(max_digits=3, decimal_places=2, default=0.12)
    peso_caso = models.DecimalField(max_digits=3, decimal_places=2, default=0.15)
    peso_subcaso = models.DecimalField(max_digits=3, decimal_places=2, default=0.25)
    peso_punto = models.DecimalField(max_digits=3, decimal_places=2, default=0.40)
    umbral_minimo = models.DecimalField(max_digits=3, decimal_places=2, default=0.15)
    activo = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'pesos_heuristica'

    def __str__(self):
        return self.nombre

class UmbralDiagnostico(models.Model):
    nivel = models.CharField(max_length=20, unique=True)
    umbral = models.DecimalField(max_digits=3, decimal_places=2)
    activo = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'umbrales_diagnostico'

    def __str__(self):
        return f"{self.nivel}: {self.umbral}"

# =====================================================
# USUARIOS Y CONVERSACIONES
# =====================================================

class Paciente(models.Model):
    """Modelo para almacenar pacientes"""
    nombre = models.CharField(max_length=100)
    identificador = models.CharField(max_length=100, blank=True, null=True)
    edad = models.IntegerField(null=True, blank=True)
    sexo = models.CharField(max_length=10, blank=True, null=True)
    nutriologo = models.ForeignKey('Nutriologo', on_delete=models.CASCADE, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    activo = models.BooleanField(default=True)

    class Meta:
        db_table = 'pacientes'
        ordering = ['-created_at']

    def __str__(self):
        return self.nombre

class Nutriologo(models.Model):
    username = models.CharField(max_length=100, unique=True)
    email = models.CharField(max_length=200, unique=True)
    nombre = models.CharField(max_length=100, blank=True)
    apellidos = models.CharField(max_length=100, blank=True)
    especialidad = models.CharField(max_length=100, blank=True)
    anos_experiencia = models.IntegerField(null=True, blank=True)
    activo = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    last_login = models.DateTimeField(null=True, blank=True)

    class Meta:
        db_table = 'nutriologos'

    def __str__(self):
        return self.username

class Conversacion(models.Model):
    """Modelo para almacenar conversaciones por paciente"""
    ESTADOS = [
        ('activa', 'Activa'),
        ('completada', 'Completada'),
        ('archivada', 'Archivada'),
    ]
    
    paciente = models.ForeignKey(Paciente, on_delete=models.CASCADE, related_name='conversaciones')
    fecha_inicio = models.DateTimeField(auto_now_add=True)
    fecha_ultimo_mensaje = models.DateTimeField(auto_now=True)
    estado = models.CharField(max_length=20, choices=ESTADOS, default='activa')
    diagnostico_final_id = models.IntegerField(null=True, blank=True)
    diagnostico_nivel = models.CharField(max_length=20, blank=True)

    class Meta:
        db_table = 'conversaciones'
        ordering = ['-fecha_inicio']

    def __str__(self):
        return f"{self.paciente.nombre} - {self.fecha_inicio.strftime('%Y-%m-%d %H:%M')}"

class Mensaje(models.Model):
    """Modelo para almacenar mensajes de una conversación"""
    ROLES = [
        ('nutriologo', 'Nutriólogo'),
        ('sistema', 'Sistema'),
    ]
    
    conversacion = models.ForeignKey(Conversacion, on_delete=models.CASCADE, related_name='mensajes')
    rol = models.CharField(max_length=20, choices=ROLES)
    texto = models.TextField()
    palabras_extraidas = models.JSONField(default=list)
    timestamp = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'mensajes'
        ordering = ['timestamp']

    def __str__(self):
        return f"{self.rol}: {self.texto[:50]}"

class ConsultaHistorica(models.Model):
    nutriologo = models.ForeignKey(Nutriologo, on_delete=models.SET_NULL, null=True, blank=True)
    paciente = models.ForeignKey(Paciente, on_delete=models.SET_NULL, null=True, blank=True)
    fecha = models.DateTimeField(auto_now_add=True)
    etiologia_ingresada = models.TextField(blank=True)
    palabras_extraidas = models.JSONField(default=list)
    resultados_sugeridos = models.JSONField(default=dict)
    caso_confirmado = models.ForeignKey(Caso, on_delete=models.SET_NULL, null=True, blank=True)
    subcaso_confirmado = models.ForeignKey(Subcaso, on_delete=models.SET_NULL, null=True, blank=True)
    punto_confirmado = models.ForeignKey(Punto, on_delete=models.SET_NULL, null=True, blank=True)
    feedback_util = models.BooleanField(null=True, blank=True)
    tiempo_procesamiento_ms = models.IntegerField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'consultas_historicas'

    def __str__(self):
        return f"Consulta {self.id} - {self.fecha}"