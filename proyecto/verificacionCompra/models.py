from django.db import models
from productos.models import Producto
from nuevoUsuario.models import Usuario
from venta.models import Venta


# Create your models here.
class VerificacionCompra(models.Model):
    idVerificacion=models.AutoField(primary_key=True)
    idVenta=models.ForeignKey(Venta,on_delete=models.CASCADE,db_column='idVenta')
    usuario=models.ForeignKey(Usuario, on_delete=models.CASCADE, db_column='idCliente')
    estado=models.CharField(max_length=40,default='En proceso')
    
    class Meta:
        db_table='confirmacionVenta'
        
    def __str__(self):
        return f"ConfirmacionVenta #{self.idVerificacion}"
