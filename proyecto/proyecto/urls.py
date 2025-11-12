"""
URL configuration for proyecto project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from . import views 


#----------------------------------------------------
urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('admin/', admin.site.urls),
    path('api/usuarios/', include('usuarios.urls')),
    path('api/formulario/', include('formulario.urls')),
    path('api/nuevoUsuario/', include('nuevoUsuario.urls')),
    path('api/productos/', include('productos.urls')),
    path('api/venta/', include('venta.urls')),
    path('api/descuentos/', include('descuentos.urls')),
    path('api/verificacionCompra/', include('verificacionCompra.urls')),

]
