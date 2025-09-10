from django.db import models

class Estudiante(models.Model):
    nombre = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    edad = models.IntegerField()

    def __str__(self):
        return self.nombre

class Curso(models.Model):
    nombre = models.CharField(max_length=100)
    duracion = models.CharField(max_length=50)  # Ej: "3 meses", "40 horas"

    def __str__(self):
        return self.nombre
