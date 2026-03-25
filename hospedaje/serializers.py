from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Habitacion, Huesped, Reserva, Pago

class HabitacionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Habitacion
        fields = '__all__'

class HuespedSerializer(serializers.ModelSerializer):
    class Meta:
        model = Huesped
        fields = '__all__'

class ReservaSerializer(serializers.ModelSerializer):
    total = serializers.DecimalField(max_digits=10, decimal_places=2, read_only=True)

    class Meta:
        model = Reserva
        fields = '__all__'

    def validate(self, attrs):
        habitacion = attrs.get('habitacion', self.instance.habitacion if self.instance else None)
        fecha_entrada = attrs.get('fecha_entrada', self.instance.fecha_entrada if self.instance else None)
        fecha_salida = attrs.get('fecha_salida', self.instance.fecha_salida if self.instance else None)

        if fecha_entrada and fecha_salida:
            if fecha_entrada >= fecha_salida:
                raise serializers.ValidationError({"fecha_salida": "La fecha de salida debe ser posterior a la de entrada."})

            # Validación de cruce de fechas (Overlap)
            queryset = Reserva.objects.filter(
                habitacion=habitacion,
                estado__in=['pendiente', 'confirmada'],
                fecha_entrada__lt=fecha_salida,
                fecha_salida__gt=fecha_entrada
            )

            # Excluir la reserva actual en caso de estar actualizando
            if self.instance:
                queryset = queryset.exclude(pk=self.instance.pk)

            if queryset.exists():
                raise serializers.ValidationError("La habitación ya se encuentra reservada en las fechas seleccionadas.")

        return attrs

class PagoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Pago
        fields = '__all__'

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ('id', 'username', 'password', 'email')

    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data.get('email', ''),
            password=validated_data['password']
        )
        return user
