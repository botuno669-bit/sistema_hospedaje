from django.contrib import admin
from .models import Habitacion, Huesped, Reserva, Pago


@admin.register(Habitacion)
class HabitacionAdmin(admin.ModelAdmin):
    list_display = ('numero', 'tipo', 'precio_noche', 'disponible')
    list_filter = ('tipo', 'disponible')
    search_fields = ('numero',)


@admin.register(Huesped)
class HuespedAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'apellido', 'dni', 'telefono', 'email')
    search_fields = ('nombre', 'apellido', 'dni')


@admin.register(Reserva)
class ReservaAdmin(admin.ModelAdmin):
    list_display = ('huesped', 'habitacion', 'fecha_entrada', 'fecha_salida', 'estado', 'total')
    list_filter = ('estado',)
    search_fields = ('huesped__nombre', 'huesped__apellido', 'habitacion__numero')


@admin.register(Pago)
class PagoAdmin(admin.ModelAdmin):
    list_display = ('reserva', 'monto', 'metodo', 'fecha')
    list_filter = ('metodo',)
