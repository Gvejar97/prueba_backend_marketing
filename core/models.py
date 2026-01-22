from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import models


class Campana(models.Model):
    nombre = models.CharField(max_length=150)
    descripcion = models.TextField(blank=True) 
    fecha_inicio = models.DateField()
    fecha_termino = models.DateField()
    participantes = models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        related_name="campanas",
        blank=True,
    )

    def clean(self): 
        if self.fecha_termino < self.fecha_inicio:
            raise ValidationError("La fecha de término no puede ser menor que la de inicio.")

    def __str__(self):
        return self.nombre


class Accion(models.Model):
    campana = models.ForeignKey(Campana, on_delete=models.CASCADE, related_name="acciones")
    nombre = models.CharField(max_length=150)
    descripcion = models.TextField(blank=True)
    fecha_inicio = models.DateField()
    fecha_termino = models.DateField()
    
    def clean(self):
        if self.fecha_termino < self.fecha_inicio:
            raise ValidationError("La fecha de término no puede ser menor que la de inicio.")
        if self.campana_id:
            if self.fecha_inicio < self.campana.fecha_inicio or self.fecha_termino > self.campana.fecha_termino:
                raise ValidationError("La acción debe estar dentro del rango de fechas de la campaña.")

    def __str__(self):
        return f"{self.campana.nombre} - {self.nombre}"

class Tarea(models.Model):
    accion = models.ForeignKey(Accion, on_delete=models.CASCADE, related_name="tareas")
    titulo = models.CharField(max_length=200)
    responsable = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="tareas_marketing",
    )
    completada = models.BooleanField(default=False)

    def __str__(self):
        return self.titulo