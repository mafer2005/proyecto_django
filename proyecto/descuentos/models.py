from django.db import models
from productos.models import Producto

# Create your models here.
class DescuentoProductos(models.Model):
    idDescuento=models.AutoField(primary_key=True)
    idProducto=models.ForeignKey(
        Producto,
        on_delete=models.DO_NOTHING,
        db_column='idProducto'
    )
    porcentaje_descuento = models.DecimalField(max_digits=5, decimal_places=2)
    
    class Meta:
        db_table='descuentos'
        managed=False
    def __str__(self):
        return f"{self.idProducto.nombre} - {self.porcentaje_descuento}%"