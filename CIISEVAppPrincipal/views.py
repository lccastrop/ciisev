from django.shortcuts import HttpResponse, render

# Create your views here.

def home(request):

    return render(request, "CIISEVAppPrincipal/home.html")

def noticias(request):

    return render(request, "CIISEVAppPrincipal/noticias.html")



def apoyo(request):

    return render(request, "CIISEVAppPrincipal/apoyo.html")
