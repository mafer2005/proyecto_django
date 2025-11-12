from django.shortcuts import render, redirect
from venta.models import Venta, DetalleVenta
from nuevoUsuario.models import Usuario
from .models import VerificacionCompra


from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from django.shortcuts import get_object_or_404

@csrf_exempt
def confirmacion(request):
    user_id = request.session.get('usuario_id')

    if not user_id:
        return JsonResponse({'error': 'Usuario no verificado'}, status=401)

    usuario = get_object_or_404(Usuario, id=user_id)

    if request.method == 'GET':

        #  Ventas reales del usuario
        ventas = Venta.objects.filter(detalleventa__idCliente=usuario).distinct()

        #  Crea verificación solo si no existe
        for v in ventas:
            VerificacionCompra.objects.get_or_create(idVenta=v, usuario=usuario)

        #  Solo verificaciones de ese usuario
        verificaciones = VerificacionCompra.objects.filter(usuario=usuario)

        data = [
            {
                "idVerificacion": v.idVerificacion,
                "venta_id": v.idVenta.idVenta,
                "estado": v.estado,
            }
            for v in verificaciones
        ]
        return JsonResponse(data, safe=False)

    if request.method == "POST":
        body = json.loads(request.body)
        venta_id = body.get("venta_id")
        estado = body.get("estado")

        verificacion = get_object_or_404(
            VerificacionCompra,
            idVenta__idVenta=venta_id,
            usuario=usuario
        )
        verificacion.estado = estado
        verificacion.save()

        return JsonResponse({'success': True, 'venta_id': venta_id, 'nuevo_estado': estado})

    return JsonResponse({'error': 'Metodo no permitido'}, status=405)
