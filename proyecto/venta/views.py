from django.shortcuts import render, redirect
from decimal import Decimal
from productos.models import Producto
from .models import Venta, DetalleVenta, Descuento
from nuevoUsuario.models import Usuario

from django.contrib.admin.views.decorators import staff_member_required
from django.utils.decorators import method_decorator
from .forms import FiltroReporteVenta
from .reports import generar_pdf_reporte
from django.urls import reverse

from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from django.shortcuts import get_object_or_404

@csrf_exempt
def pago_view(request):
    # Recuperar los productos del carrito 
    carrito = request.session.get('carrito', {})
        # mostrando el formulario
    carrito = request.session.get('carrito', {})
    if not carrito:
        return JsonResponse({
        'message': 'Carrito vacío',
        'productos': [],
        'subtotal': 0,
        'total_descuento': 0,
        'total': 0
    })
    productos = Producto.objects.filter(idProducto__in=carrito)

    subtotal = Decimal('0.00')
    total_descuento = Decimal('0.00')

    # Calcular subtotal y descuentos por producto
    for producto in productos:
        precio = Decimal(producto.precio)
        descuento_obj = Descuento.objects.filter(idProducto=producto).first()

        if descuento_obj:
            descuento = (precio * descuento_obj.porcentaje_descuento) / 100
            total_descuento += descuento
        subtotal += precio

    total = subtotal - total_descuento

    #  formulario de pago
    if request.method == 'POST':
        try:
            data=json.loads(request.body)
        except json.JSONDecodeError:
            return JsonResponse({'error':'JSON invalido'},status=400)
    
        nombreTitular = data.get('nombreTitular')
        numeroTarjeta = data.get('numeroTarjeta')
        fecha = data.get('fecha')
        
        if not(nombreTitular and numeroTarjeta and fecha):
            return JsonResponse({'error':'Faltan datos obligatorios'},status=400)

        # Crear la venta en la tabla 
        venta = Venta.objects.create(
            total=total,
            fecha=fecha,
            nombreTitular=nombreTitular,
            numeroTarjeta=numeroTarjeta
        )
        
        user_id = request.session.get('usuario_id')
        usuario = Usuario.objects.get(id=user_id) if user_id else None

        # Crear un detalle por cada producto del carrito
        for producto in productos:
            descuento_obj = Descuento.objects.filter(idProducto=producto).first()
            id_desc = descuento_obj.idDescuento if descuento_obj else None
            precio_base = Decimal(producto.precio)

            # Calcular precio final con descuento
            if descuento_obj:
                precio_final = precio_base - (precio_base * descuento_obj.porcentaje_descuento / 100)
            else:
                precio_final = precio_base
            
            
            DetalleVenta.objects.create(
                idVenta=venta,
                idProducto=producto,
                idDescuento=id_desc,
                cantidad=1,  # --------
                nombreProducto=producto.nombre,
                precio=precio_final,
                idCliente=usuario
                
            )

        # Vaciar carrito después de guardar
        request.session['carrito'] = {}
        request.session.modified = True

        # Redirigir a la confirmación
        return JsonResponse({
            'message': 'Pago procesado con éxito',
            'venta_id': venta.idVenta,
            'total': str(total)
        })

    # mostrando el formulario
    productos_json = []
    for p in productos:
        descuento_obj = Descuento.objects.filter(idProducto=p).first()
        descuento = float(descuento_obj.porcentaje_descuento) if descuento_obj else 0
        productos_json.append({
            'id': p.idProducto,
            'nombre': p.nombre,
            'precio': float(p.precio),
            'descuento': descuento,
            'imagen': p.imagen_url(),
            
        })

    return JsonResponse({
        'productos': productos_json,
        'subtotal': float(subtotal),
        'total_descuento': float(total_descuento),
        'total': float(total)
    })
    
    

    





#-----------------------------------
@staff_member_required  # Solo usuarios con acceso al admin
def reporte_admin_view(request):
    form = FiltroReporteVenta(request.GET or None)
    ventas = Venta.objects.all()

    if form.is_valid():
        
        producto = form.cleaned_data.get('producto')
        categoria = form.cleaned_data.get('categoria')
        cliente = form.cleaned_data.get('cliente')

        

        
        if producto:
            ventas = ventas.filter(detalleventa__idProducto=producto)

        
        if categoria:
            ventas = ventas.filter(detalleventa__idProducto__categoria=categoria)

        if cliente:
            ventas = ventas.filter(detalleventa__idCliente=cliente)

        ventas = ventas.distinct()


    
    if 'pdf' in request.GET:
        return generar_pdf_reporte(ventas)
    
    if 'ver' in request.GET:
        params = request.GET.urlencode()
        url = reverse('reporte_web')
        return redirect(f"{url}?{params}")


    return render(request, 'venta/reporte_ventas.html', {
        'form': form,
        'ventas': ventas
    })
    
    

def reporte_web_view(request):
    form = FiltroReporteVenta(request.GET or None)
    ventas = Venta.objects.all()

    if form.is_valid():
        fecha = form.cleaned_data.get('fecha')
        producto = form.cleaned_data.get('producto')
        categoria = form.cleaned_data.get('categoria')
        cliente = form.cleaned_data.get('cliente')

        if fecha:
            ventas = ventas.filter(fecha=fecha)

        if producto:
            ventas = ventas.filter(detalleventa__idProducto=producto)

        if categoria:
            ventas = ventas.filter(detalleventa__idProducto__categoria=categoria)

        if cliente:
            ventas = ventas.filter(detalleventa__idCliente=cliente)

        ventas = ventas.distinct()

    return render(request, 'venta/reporte_web.html', {
        'form': form,
        'ventas': ventas
    })
