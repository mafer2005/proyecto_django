from django.urls import path
from . import views

urlpatterns = [
    path('verificacion/',views.confirmacion,name='verificacion')
]
