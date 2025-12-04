from django.db import models
from users.models import Employee

class Client(models.Model):
    rut = models.CharField(max_length=12, unique=True)
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    address = models.CharField(max_length=200)

    def __str__(self):
        return self.name

class Cotizacion(models.Model):
    ESTADO_CHOICES = [
        ('PENDIENTE', 'Pendiente'),
        ('APROBADA', 'Aprobada'),
        ('RECHAZADA', 'Rechazada'),
    ]
    client = models.ForeignKey(Client, on_delete=models.CASCADE, related_name='cotizaciones')
    employee = models.ForeignKey(Employee, on_delete=models.SET_NULL, null=True, related_name='cotizaciones')
    date = models.DateField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=ESTADO_CHOICES, default='PENDIENTE')

    def __str__(self):
        return f"Cotización #{self.id} - {self.client.name}"

class Ventana(models.Model):
    cotizacion = models.ForeignKey(Cotizacion, on_delete=models.CASCADE, related_name='ventanas')
    width = models.FloatField(verbose_name="Ancho")
    height = models.FloatField(verbose_name="Alto")
    aluminum_color = models.CharField(max_length=50, verbose_name="Color Aluminio")
    glass_type = models.CharField(max_length=50, verbose_name="Tipo Vidrio")
    sale_price = models.IntegerField(verbose_name="Precio Venta")

    def __str__(self):
        return f"Ventana {self.width}x{self.height}"

class Proyecto(models.Model):
    ESTADO_CHOICES = [
        ('EN_PROCESO', 'En Proceso'),
        ('TERMINADO', 'Terminado'),
        ('ENTREGADO', 'Entregado'),
    ]
    cotizacion = models.OneToOneField(Cotizacion, on_delete=models.CASCADE, related_name='proyecto')
    start_date = models.DateField(verbose_name="Fecha Inicio")
    status = models.CharField(max_length=20, choices=ESTADO_CHOICES, default='EN_PROCESO', verbose_name="Estado Proyecto")
    delivery_address = models.CharField(max_length=200, verbose_name="Dirección Entrega")
    notes = models.TextField(blank=True, verbose_name="Anotaciones")
    extra_value = models.IntegerField(default=0, verbose_name="Valor Extra")

    @property
    def sale_value(self):
        return sum(v.sale_price for v in self.cotizacion.ventanas.all())

    @property
    def total_value(self):
        return self.sale_value + self.extra_value

    def __str__(self):
        return f"Proyecto #{self.id} - {self.cotizacion.client.name}"
