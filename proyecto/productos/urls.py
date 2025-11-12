from django.urls import path
from . import views

urlpatterns = [
    path('productos/', views.productos_view, name='productos'),
    path('carrito/agregar/<int:id_producto>/', views.agregar_carrito, name='agregar_carrito'),
    path('carrito/', views.mostrar_carrito, name='mostrar_carrito'),
    path('carrito/quitar/<int:id_producto>/',views.quitar_carrito,name='quitar_carrito'),
    path('carrito/eliminar/',views.borrar,name='borrar_carrito'),
]
