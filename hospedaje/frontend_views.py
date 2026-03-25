from django.shortcuts import render

def index(request):
    return render(request, 'hospedaje/index.html')

def habitaciones(request):
    return render(request, 'hospedaje/habitaciones.html')

def huespedes(request):
    return render(request, 'hospedaje/huespedes.html')

def reservas(request):
    return render(request, 'hospedaje/reservas.html')

def pagos(request):
    return render(request, 'hospedaje/pagos.html')

def login_view(request):
    return render(request, 'hospedaje/login.html')

def register_view(request):
    return render(request, 'hospedaje/register.html')
