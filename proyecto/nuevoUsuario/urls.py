from django.urls import path
from . import views

urlpatterns = [        #entra aca              #nombre interno para identificar
    path('registro/', views.registrar_usuario, name='registrar_usuario'),
]
