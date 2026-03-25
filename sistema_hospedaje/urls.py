from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework.authtoken.views import obtain_auth_token

from hospedaje.views import (
    HabitacionViewSet,
    HuespedViewSet,
    ReservaViewSet,
    PagoViewSet,
    RegisterView,
    LogoutView
)
from hospedaje.frontend_views import (
    index, habitaciones, huespedes, reservas, pagos, login_view, register_view
)

router = DefaultRouter()
router.register(r'huespedes', HuespedViewSet, basename='huesped')
router.register(r'habitaciones', HabitacionViewSet, basename='habitacion')
router.register(r'reservas', ReservaViewSet, basename='reserva')
router.register(r'pagos', PagoViewSet, basename='pago')

urlpatterns = [
    path('admin/', admin.site.urls),
    # API
    path('api/', include(router.urls)),
    path('api/register/', RegisterView.as_view(), name='api_register'),
    path('api/login/', obtain_auth_token, name='api_login'),
    path('api/logout/', LogoutView.as_view(), name='api_logout'),
    # Frontend
    path('', index, name='index'),
    path('habitaciones/', habitaciones, name='habitaciones'),
    path('huespedes/', huespedes, name='huespedes'),
    path('reservas/', reservas, name='reservas'),
    path('pagos/', pagos, name='pagos'),
    path('login/', login_view, name='login'),
    path('register/', register_view, name='register'),
]
