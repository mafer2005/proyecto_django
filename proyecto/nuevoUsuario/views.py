from django.shortcuts import render, redirect
from .forms import UsuarioForm
from .models import Usuario


from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json


@csrf_exempt 

def registrar_usuario(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)  #leer json del front
        
            usuario=Usuario.objects.create(
                nombre=data['nombre'],
                apellidoPaterno=data['apellidoPaterno'],
                apellidoMaterno=data['apellidoMaterno'],
                edad=data['edad'],
                correo=data['correo']
            )
            usuario.set_password(data['contrasenia'])
            usuario.save()#guarda enla bd
            
            return JsonResponse({'mensaje':'Usuario registrado con exito'}) 
        
        except Exception as e:
            return JsonResponse({'error':str(e)},status=400)
        
    return JsonResponse({'error':'Metodo no permitido'},status=400)
    