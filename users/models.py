from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver

class Employee(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='employee')
    rut = models.CharField(max_length=12, unique=True, null=True, blank=True)
    phone = models.CharField(max_length=15, blank=True, null=True)
    is_admin = models.BooleanField(default=False, verbose_name="Permisos de Administrador")
    status = models.BooleanField(default=True, verbose_name="Activo")

    def __str__(self):
        return f"{self.user.get_full_name()} ({self.rut})"

@receiver(post_save, sender=User)
def create_user_employee(sender, instance, created, **kwargs):
    if created:
        Employee.objects.create(user=instance)

@receiver(post_save, sender=User)
def save_user_employee(sender, instance, **kwargs):
    if hasattr(instance, 'employee'):
        instance.employee.save()
