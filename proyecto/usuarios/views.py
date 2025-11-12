from django.shortcuts import render, redirect
from django.contrib import messages
from nuevoUsuario.models import Usuario
from django.contrib.auth.hashers import check_password  # para comparar contraseñas encriptadas


from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json

#inicio de sesión
@csrf_exempt
def login_view(request):
    if request.method == 'POST':
        try:
            data=json.loads(request.body)
            correo=data.get('correo')
            contrasenia=data.get('contrasenia')
            
            try:
                usuario = Usuario.objects.get(correo=correo)
            except Usuario.DoesNotExist:
                return JsonResponse({'error':'El correo no existe'},status=404) 

                # Verificamos la contraseña encriptada
            if check_password(contrasenia, usuario.password):
                request.session['usuario_id'] = usuario.id
                #request.session.modified = True
                request.session.save()
                return JsonResponse({'mensaje':'Verificacion correcta'},status=200) 
            else :
                return JsonResponse({'error':'Contraseña incorrecta'},status=401) 
        
        except json.JSONDecodeError:
            return JsonResponse({'error':'JSON invalido'},status=400)
        except Exception as e:
            return JsonResponse({'error':str(e)},status=500)

    return JsonResponse({'error':'Metodo no permitido'},status=405)


@csrf_exempt
#  Vista del perfil
def perfil_view(request):
    usuario_id = request.session.get('usuario_id')  # obtenemos el ID guardado en la sesión

    if not usuario_id:
        return JsonResponse({'error':'No se inicio sesion'},status=401)
    
    try:
        usuario = Usuario.objects.get(id=usuario_id)
    except Usuario.DoesNotExist:
        return JsonResponse({'error':'Usuario no encontrado'},status=404)

    data={
        'nombre':usuario.nombre,
        'apellidoPaterno':usuario.apellidoPaterno,
        'apellidoMaterno':usuario.apellidoMaterno,
        'edad':usuario.edad,
        'correo':usuario.correo,
    }

    return JsonResponse({'usuario':data},status=200)


#  cerrar sesion 
@csrf_exempt
def logout_view(request):
    if request.method=='POST':
        request.session.flush()  # elimina todos los datos de la sesión
        return JsonResponse({'mensaje':'Has cerrado sesión'},status=200)
    return JsonResponse({'error':'Metodo no permitido'},status=405)
