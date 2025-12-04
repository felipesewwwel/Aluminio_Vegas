from django.db import models

class Producto(models.Model):
    nombre = models.CharField(max_length=100)
    tipo = models.CharField(max_length=50)
    precio = models.IntegerField()
    cantidad = models.IntegerField()
    otro_dato = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return self.nombre
