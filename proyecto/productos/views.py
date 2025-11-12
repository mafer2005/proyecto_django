from django.shortcuts import render,redirect,get_object_or_404
from .models import Producto

from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json

@csrf_exempt
def productos_view(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
        except json.JSONDecodeError:
            return JsonResponse({'error': 'JSON inválido'}, status=400)

        productos = Producto.objects.all()

        nombre = data.get('nombre')
        categoria = data.get('categoria')
        precio_max = data.get('precio_max')

        if nombre:
            productos = productos.filter(nombre__icontains=nombre)
        if categoria:
            productos = productos.filter(categoria__icontains=categoria)
        if precio_max:
            try:
                precio_max = float(precio_max)
                productos = productos.filter(precio__lte=precio_max)
            except ValueError:
                pass
            
        lista = [{
            'idProducto': p.idProducto,
            'nombre': p.nombre,
            'precio': float(p.precio),
            'categoria': p.categoria,
            'cantidad': p.cantidad,
            'imagen': p.imagen_url(),
        } for p in productos]
        
        return JsonResponse({'productos':lista},safe=False)
    return JsonResponse({'error':'metodo no permitido'},status=405)
        
@csrf_exempt
def agregar_carrito(request,id_producto):
        carrito = request.session.get('carrito', {})
        
        id_producto=str(id_producto)
        carrito[id_producto]=carrito.get(id_producto,0)+1
    
        request.session['carrito']=carrito
        return JsonResponse({'message':'Producto agregado','carrito':carrito})
@csrf_exempt   
def quitar_carrito(request,id_producto):
    carrito=request.session.get('carrito',{})
    id_producto=str(id_producto)
    
    if id_producto in carrito:
        carrito[id_producto]-=1
        if carrito[id_producto]<=0:
            del carrito[id_producto]
    request.session['carrito']=carrito
    return JsonResponse({'message':'Producto quitado','carrito':carrito})



@csrf_exempt
def mostrar_carrito(request):
    carrito = request.session.get('carrito', {})
    
    if not carrito:
        return JsonResponse({'productos':[],'total':0})
        
    productos = Producto.objects.filter(idProducto__in=carrito.keys())
    
    lista=[]
    total=0
    
    
    #agregar cantidad a cada producto
    for producto in productos:
        cantidad=carrito.get(str(producto.idProducto),0)
        subtotal=float(producto.precio)*cantidad
        total+=subtotal
        lista.append({
            'idProducto': producto.idProducto,
            'nombre': producto.nombre,
            'precio': float(producto.precio),
            'categoria': producto.categoria,
            'cantidad': cantidad,
            'subtotal': subtotal,
            'imagen': producto.imagen_url()
        })
    return JsonResponse({'productos':lista,'total':total})
    

@csrf_exempt
def borrar(request):
    request.session['carrito']={}
    return JsonResponse({'message':'Se borro carrito','carrito':{}})