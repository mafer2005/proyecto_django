from django.urls import path
from .views import obtener_descuentos

urlpatterns = [
    path('descuentos/', obtener_descuentos),
]
