from django.urls import path
from . import views

urlpatterns = [
    path('formulario_de_contacto/',views.registrarFormulario,name='formulario_de_contacto'),
]
