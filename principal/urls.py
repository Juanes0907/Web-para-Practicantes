from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),

    # Apartados existentes
    path('agregar_caso/', views.agregar_caso, name='agregar_caso'),
    path('ver_casos/', views.ver_casos, name='ver_casos'),
    path('agregar_link/', views.agregar_link, name='agregar_link'),
    path('ver_links/', views.ver_links, name='ver_links'),
    path('subir_horario/', views.subir_horario, name='subir_horario'),
    path('ver_horario/', views.ver_horario, name='ver_horario'),
    path('calendario/', views.calendario, name='calendario'),
    path('subir_contacto/', views.subir_contacto, name='subir_contacto'),
    path('ver_contactos/', views.ver_contactos, name='ver_contactos'),
    path('subir_respuesta/', views.subir_respuesta, name='subir_respuesta'),
    path('ver_respuestas/', views.ver_respuestas, name='ver_respuestas'),
    path('info_cypress/', views.info_cypress, name='info_cypress'),
    path('consultas/', views.consultas, name='consultas'),

]
