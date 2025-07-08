from django.db import models

class Caso(models.Model):
    titulo = models.CharField(max_length=200)
    descripcion = models.TextField()

    def __str__(self):
        return self.titulo

class Link(models.Model):
    titulo = models.CharField(max_length=200)
    url = models.URLField()

    def __str__(self):
        return self.titulo

class Horario(models.Model):
    imagen = models.ImageField(upload_to='horarios/')

    def __str__(self):
        return f"Horario {self.id}"

class Contacto(models.Model):
    nombre = models.CharField(max_length=100)
    telefono = models.CharField(max_length=100)
    email = models.EmailField(blank=True, null=True)

    def __str__(self):
        return self.nombre

class Respuesta(models.Model):
    titulo = models.CharField(max_length=200)  # nuevo campo
    mensaje = models.TextField()
    fecha = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.titulo

