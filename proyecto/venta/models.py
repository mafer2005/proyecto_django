from django.db import models
from productos.models import Producto
from nuevoUsuario.models import Usuario



class Venta(models.Model):
    idVenta = models.AutoField(primary_key=True)
    total = models.DecimalField(max_digits=10, decimal_places=2)
    fecha = models.CharField(max_length=10)
    nombreTitular = models.CharField(max_length=150)
    numeroTarjeta = models.CharField(max_length=30)

    class Meta:
        db_table = 'ventas'

    def __str__(self):
        return f"Venta #{self.idVenta}"#Venta #7.


class DetalleVenta(models.Model):
    idDetalleVenta = models.AutoField(primary_key=True)
    idVenta = models.ForeignKey(Venta, on_delete=models.CASCADE, db_column='idVenta')
    idProducto = models.ForeignKey(Producto, on_delete=models.PROTECT, db_column='idProducto')
    idDescuento = models.IntegerField(null=True, blank=True)
    cantidad = models.IntegerField()
    nombreProducto = models.CharField(max_length=100)
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    idCliente = models.ForeignKey(Usuario, on_delete=models.CASCADE, db_column='idCliente', null=True, blank=True)#lo de blank pueda quedar vacio

    
    class Meta:
        db_table = 'detalleventa'

    def __str__(self):
        return f"{self.nombreProducto} x{self.cantidad}"


class Descuento(models.Model):
    idDescuento = models.AutoField(primary_key=True)
    idProducto = models.ForeignKey(
        Producto,
        on_delete=models.DO_NOTHING,
        db_column='idProducto'
    )
    porcentaje_descuento = models.DecimalField(max_digits=5, decimal_places=2)

    class Meta:
        db_table = 'descuentos'  
        managed = False  

    def __str__(self):
        return f"{self.idProducto.nombre} - {self.porcentaje_descuento}%"
