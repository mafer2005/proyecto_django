from django.shortcuts import render,redirect
from .models import Formulario
from django.contrib import messages

from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json

# Create your views here.

@csrf_exempt
def registrarFormulario(request):
    if request.method=='POST':
        try:
            data=json.loads(request.body)
            
            formulario=Formulario.objects.create(
                correo=data['correo'],
                comentario=data['comentario']
            )
            
            formulario.save()
            return JsonResponse({'mensaje':'Formulario enviado con exito'})
        except Exception as e:
            return JsonResponse({'error':str(e)},status=400)
    return JsonResponse({'error':'Metodo no permitido'},status=400)



