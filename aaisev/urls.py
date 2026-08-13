from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [

    path('', views.homeAaisev, name="HomeAaisev"),
    path('Archivos/', views.lista_archivos, name="lista_archivos"),
    path('Archivos/upload/', views.subir_archivo, name="subir_archivo"),
    path('Archivos/eliminar/<int:archivo_id>', views.eliminar_archivo, name="eliminar_archivo"),
    path('Archivos/mineria_Datos', views.mineria_Datos, name="mineria_Datos"),
 
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)