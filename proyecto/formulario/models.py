from django.db import models

# Create your models here.
class Formulario(models.Model):
    idFormulario=models.AutoField(primary_key=True)
    correo=models.CharField(max_length=400)
    comentario=models.CharField(max_length=600)
    
    #CLASE que representa la tabla
    class Meta:#metadatos
        db_table='formulario'