from django.shortcuts import render
from django.http import JsonResponse
from .models import DescuentoProductos
from .models import Producto
# Create your views here.

def obtener_descuentos(request):
    descuentos=DescuentoProductos.objects.all()
    productos=Producto.objects.all()
    
    data = [
    {
        "idDescuento": d.idDescuento,
        "idProducto": d.idProducto.idProducto,
        "nombreProducto": d.idProducto.nombre,
        "porcentaje": float(d.porcentaje_descuento),
        "imagen": d.idProducto.imagen_url()

    }
    for d in descuentos
]
    
    return JsonResponse({"descuentos":data})
