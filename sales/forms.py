from django import forms
from .models import Client, Cotizacion, Ventana, Proyecto

class ClientForm(forms.ModelForm):
    class Meta:
        model = Client
        fields = '__all__'
        widgets = {
            'rut': forms.TextInput(attrs={'class': 'form-control'}),
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'phone': forms.TextInput(attrs={'class': 'form-control'}),
            'address': forms.TextInput(attrs={'class': 'form-control'}),
        }

class CotizacionForm(forms.ModelForm):
    class Meta:
        model = Cotizacion
        fields = ['client', 'status']
        widgets = {
            'client': forms.Select(attrs={'class': 'form-select'}),
            'status': forms.Select(attrs={'class': 'form-select'}),
        }

class VentanaForm(forms.ModelForm):
    class Meta:
        model = Ventana
        fields = ['width', 'height', 'aluminum_color', 'glass_type', 'sale_price']
        widgets = {
            'width': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Ancho'}),
            'height': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Alto'}),
            'aluminum_color': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Color'}),
            'glass_type': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Vidrio'}),
            'sale_price': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Precio'}),
        }

class ProyectoForm(forms.ModelForm):
    class Meta:
        model = Proyecto
        fields = ['cotizacion', 'start_date', 'status', 'delivery_address', 'notes', 'extra_value']
        widgets = {
            'cotizacion': forms.Select(attrs={'class': 'form-select'}),
            'start_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'status': forms.Select(attrs={'class': 'form-select'}),
            'delivery_address': forms.TextInput(attrs={'class': 'form-control'}),
            'notes': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'extra_value': forms.NumberInput(attrs={'class': 'form-control'}),
        }
