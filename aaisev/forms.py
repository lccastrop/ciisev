from django import forms
from .models import Archivo,busquedas_twitter_Mining

class FormularioArchivo(forms.ModelForm):
    class Meta:
        model = Archivo
        fields = ('titulo', 'autor', 'archivoPlano', 'usuario')
        exclude=["usuario"]

class Twitter_Mining_Form(forms.ModelForm):
    class Meta:
        model = busquedas_twitter_Mining
        fields = [
            'fecha_inicial',
            'fecha_final',
            'nombre_usuario',
            'incluir_retweets'
        ]
        labels ={
            'fecha_inicial': 'Fecha Inicial',
            'fecha_final': 'Fecha Final',
            'nombre_usuario':'User Twitter',
            'incluir_retweets':'Incluir retweets'
        }
        widgets={
            'fecha_inicial': forms.DateInput(attrs={'type':'date'}),
            'fecha_final': forms.DateInput(attrs={'type':'date'}),
            'nombre_usuario':forms.TextInput(),
            'incluir_retweets':forms.CheckboxInput()
        }




