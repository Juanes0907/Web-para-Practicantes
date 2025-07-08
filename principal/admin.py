from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Caso, Link, Horario, Contacto, Respuesta

admin.site.register(Caso)
admin.site.register(Link)
admin.site.register(Horario)
admin.site.register(Contacto)
admin.site.register(Respuesta)
