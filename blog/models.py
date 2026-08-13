from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Categoria(models.Model):
    nombre=models.CharField(max_length=50)
    created=models.DateTimeField(auto_now_add=True)
    updated=models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name='categoria'
        verbose_name_plural='categorias'

    def __str__(self):
        return self.nombre

class Publicacion(models.Model):
    titulo=models.CharField(max_length=200)
    autor=models.CharField(max_length=100, default="anónimo")
    resumen=models.CharField(max_length=1500)
    archivopdf=models.FileField(upload_to='blog')
    usuario=models.ForeignKey(User, on_delete=models.CASCADE)
    categorias=models.ManyToManyField(Categoria)
    created=models.DateTimeField(auto_now_add=True)
    updated=models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name='publicacion'
        verbose_name_plural='publicaciones'

    def __str__(self):
        return self.titulo
