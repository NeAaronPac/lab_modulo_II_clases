from django.contrib.auth.models import User
from django.db import models

from owner.models import Owner


# Create your models here.
class Pokemon(models.Model):
    nombre = models.CharField(max_length=100)
    genero = models.CharField(max_length=30)
    locacion = models.CharField(max_length=50, blank=True)
    #Relacion FK con Owner
    owner = models.ForeignKey(Owner, on_delete=models.CASCADE)
    creado = models.DateTimeField(auto_now_add=True)



