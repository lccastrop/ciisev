import os
from unittest.util import _MAX_LENGTH
from django.db import models
from django.contrib.auth.models import User
from django.core.validators import FileExtensionValidator

class Archivo(models.Model):
    titulo=models.CharField(max_length=100)
    autor=models.CharField(max_length=100)
    archivoPlano=models.FileField(upload_to='Archivos/archivoPlanos/', validators=[FileExtensionValidator(allowed_extensions=["csv","txt"])])
    usuario=models.ForeignKey(User, on_delete=models.CASCADE)

    def delete(self, *args, **kwargs):
        if os.path.isfile(self.archivoPlano.path):
            os.remove(self.archivoPlano.path)
        super(Archivo, self).delete(*args, **kwargs)

    def __str__(self):
        return self.titulo

class busquedas_twitter_Mining(models.Model):
    fecha_inicial=models.DateField();
    fecha_final=models.DateField();
    nombre_usuario=models.CharField(max_length=20);
    incluir_retweets=models.BooleanField();

