from django.db import models
from django.contrib.auth.models import AbstractUser, User
from django.db import models
from django.conf import settings
import os

# Create your models here.

class UsuarioPersonalizado(AbstractUser):
    telefono = models.IntegerField(blank=True, null=True)


    #con esto puedo identificar el tipo de usuario
    # TIPO_CHOICES = (
    #     ('cliente', 'Cliente'),
    #     ('administrador', 'Administrador'),
    #     ('vendedor', 'Vendedor'),
    # )
    # tipo_usuario = models.CharField(max_length=21, choices=TIPO_CHOICES, default='cliente')

    def __str__(self):
        return f"{self.username}"

# Función para definir la ruta de almacenamiento de la foto de perfil
def ruta_foto_perfil(instance, filename):
    # instance.user.username => nombre del usuario asociado al perfil
    nombre_usuario = instance.user.username
    return os.path.join('fotos_perfil', nombre_usuario, filename)

# Modelo para almacenar la foto de perfil del usuario
class Perfil(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    foto_perfil = models.ImageField(upload_to=ruta_foto_perfil, default='fotos_perfil/default.jpg')

    def __str__(self):
        return f'Perfil de {self.user.username}'