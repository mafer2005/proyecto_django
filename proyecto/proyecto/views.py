from django.shortcuts import redirect

def inicio(request):
    return redirect('api/venta/reporte_ventas/')
