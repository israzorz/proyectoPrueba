from django import forms
from .models import Cliente, Tienda

class ClienteForm(forms.Form):
    nombre = forms.CharField(label='Nombre', required=True)
    correo = forms.EmailField(label='Correo Electrónico', required=True)

class TiendaForm(forms.Form):
    nombre = forms.CharField(label='Nombre de la Tienda', required=True)
    direccion = forms.CharField(label='Dirección', required=True)

class CompraForm(forms.Form):
    fecha = forms.DateField(label='Fecha de Compra', required=True, widget=forms.SelectDateWidget)
    monto = forms.DecimalField(label='Monto', required=True, max_digits=10, decimal_places=2)

    cliente = forms.ModelChoiceField(
        queryset=Cliente.objects.all(),
        label="Cliente",
        required=True
    )

    tienda = forms.ModelChoiceField(
        queryset=Tienda.objects.all(),
        label="Tienda",
        required=True
    )
