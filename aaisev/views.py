from pdb import post_mortem
from django.shortcuts import render, redirect
from django.core.files.storage import FileSystemStorage
from django.contrib.auth.models import User
from django.contrib import messages

from aaisev.forms import FormularioArchivo,Twitter_Mining_Form
from .models import Archivo

def mineria_Datos(request):
    if request.method =='post':
        form = Twitter_Mining_Form(request.POST)
        if form.is_valid():
            form.save()
        return redirect('mineria_Datos')
    else: 
        form = Twitter_Mining_Form()
    return render(request, 'Aaisev/mineria_Datos.html', {'form':form})

def homeAaisev(request):
    return render(request, "Aaisev/homeAaisev.html")

""" def upload(request):
    context = {}
    if request.method == 'POST':
        uploaded_file=request.FILES['document']
        fs=FileSystemStorage()
        name = fs.save(uploaded_file.name, uploaded_file)
        context['url'] = fs.url(name)
    return render(request, 'Aaisev/upload.html', context) """


def lista_archivos(request):
    Archivos = Archivo.objects.filter(usuario=request.user).all()
    return render(request, 'Aaisev/lista_archivos.html',{
        'Archivos':Archivos
    })

def subir_archivo(request):
    if request.method=='POST':
        form=FormularioArchivo(request.POST, request.FILES)
        if form.is_valid():
            form = form.save(commit=False)
            form.usuario = request.user
            print("El nombre del archivo es: ", form.archivoPlano.name)
            print("El path del archivo es: ", form.archivoPlano.path[-4:-0])
            print("El tamaño del archivo es: ", form.archivoPlano.size)
            form.save()
            return redirect('lista_archivos')
    else:
        form=FormularioArchivo()
    return render(request, 'Aaisev/subir_archivo.html', {
        'form': form
    })

def eliminar_archivo(request, archivo_id):
    try:
        archivo = Archivo.objects.get(pk=archivo_id)
    
    except Archivo.DoesNotExist:
        messages.error(request, "El archivo que quieres eliminar no existe")
        return redirect('lista_archivos')

    if archivo.usuario != request.user:
        messages.error(request, "No puedes eliminar este archivo")
        return redirect('lista_archivos')

    archivo.delete()
    messages.success(request, "El archivo ha sido eliminado")
    return redirect('lista_archivos')

    