from django import forms
from productos.models import Producto
from nuevoUsuario.models import Usuario

class FiltroReporteVenta(forms.Form):
    producto = forms.ModelChoiceField(queryset=Producto.objects.all(), required=False)
    categoria = forms.CharField(required=False, max_length=50)
    cliente = forms.ModelChoiceField(queryset=Usuario.objects.all(), required=False)
