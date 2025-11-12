from django import forms
from .models import Usuario

class UsuarioForm(forms.ModelForm):
    contrasenia = forms.CharField(
        label="Contraseña",#texto
        widget=forms.PasswordInput(attrs={'class': 'form-control'})#html
    )

    class Meta:
        model = Usuario
        fields = ['nombre', 'apellidoPaterno', 'apellidoMaterno', 'edad', 'correo', 'contrasenia']
        labels = {
            'nombre': 'Nombre',
            'apellidoPaterno': 'Apellido paterno',
            'apellidoMaterno': 'Apellido materno',
            'edad': 'Edad',
            'correo': 'Correo electrónico',
        }
