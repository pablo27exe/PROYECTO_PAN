# apps/diagnosticos/urls.py

from django.urls import path
from . import views

urlpatterns = [
    # Autenticación
    path('', views.login_view, name='login'),
    path('registro/', views.registro_view, name='registro'),
    path('logout/', views.logout_view, name='logout'),
    
    # Chat (vistas HTML)
    path('chat/', views.chat_view, name='chat'),
    
    # API endpoints
    path('api/iniciar-conversacion/', views.iniciar_conversacion, name='iniciar_conversacion'),
    path('api/procesar-mensaje/', views.procesar_mensaje, name='procesar_mensaje'),
    path('api/conversacion/<int:conversacion_id>/', views.obtener_conversacion, name='obtener_conversacion'),
    path('api/mis-conversaciones/', views.mis_conversaciones, name='mis_conversaciones'),
    path('api/conversacion/<int:conversacion_id>/eliminar/', views.eliminar_conversacion, name='eliminar_conversacion'),
    path('api/confirmar-diagnostico/', views.confirmar_diagnostico, name='confirmar_diagnostico'),
    path('api/rechazar-diagnostico/',  views.rechazar_diagnostico,  name='rechazar_diagnostico'),
]