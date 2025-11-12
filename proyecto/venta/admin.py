from django.contrib import admin
from django.urls import reverse
from .models import Venta, DetalleVenta, Descuento

# 🔹 ADMIN DE VENTAS
@admin.register(Venta)
class VentaAdmin(admin.ModelAdmin):
    list_display = ('idVenta', 'fecha', 'nombreTitular', 'total')
    search_fields = ('nombreTitular',)
    list_filter = ('fecha',)  

    def changelist_view(self, request, extra_context=None):
        if not extra_context:
            extra_context = {}
        extra_context['reporte_url'] = reverse('reporte_ventas')
        return super().changelist_view(request, extra_context=extra_context)



@admin.register(DetalleVenta)
class DetalleVentaAdmin(admin.ModelAdmin):
    list_display = ('idDetalleVenta', 'idVenta', 'nombreProducto', 'cantidad', 'precio')
    search_fields = ('nombreProducto',)
    list_filter = ('idVenta__fecha',)


@admin.register(Descuento)
class DescuentoAdmin(admin.ModelAdmin):
    list_display = ('idDescuento', 'idProducto', 'porcentaje_descuento')
