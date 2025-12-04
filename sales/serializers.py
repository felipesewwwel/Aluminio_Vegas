from rest_framework import serializers
from .models import Client, Cotizacion, Ventana, Proyecto

class ClientSerializer(serializers.ModelSerializer):
    class Meta:
        model = Client
        fields = '__all__'

class VentanaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Ventana
        fields = '__all__'

class CotizacionSerializer(serializers.ModelSerializer):
    ventanas = VentanaSerializer(many=True, read_only=True)
    class Meta:
        model = Cotizacion
        fields = '__all__'

class ProyectoSerializer(serializers.ModelSerializer):
    cotizacion = CotizacionSerializer(read_only=True)
    sale_value = serializers.ReadOnlyField()
    total_value = serializers.ReadOnlyField()
    
    class Meta:
        model = Proyecto
        fields = '__all__'
