from django.db import models

# Create your models here.
class Producto(models.Model):
    idProducto=models.AutoField(primary_key=True)
    nombre=models.CharField(max_length=80)
    precio=models.DecimalField(max_digits=10,decimal_places=2)
    categoria=models.CharField(max_length=50)
    cantidad=models.IntegerField()
    
    class Meta:
        managed=False#no modifica ni crea la tabla
        db_table='productos'
        
    def imagen_url(self):
        #-----------------
        return f"http://192.168.1.10:8000/static/img/{self.idProducto}.jpg"
        