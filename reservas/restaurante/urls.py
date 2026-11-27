from django.urls import path
from rest_framework.routers import DefaultRouter

from .views import (
    RestauranteViewSet,
    SucursalViewSet,
    ClienteViewSet,
    MesaViewSet,
    EstadoReservaViewSet,
    ReservaViewSet,
    MetodoPagoViewSet,
    PagoViewSet,
    ClienteListView,
    ClienteDetailView,
    ClienteCreateView,
    ClienteUpdateView,
    ClienteDeleteView,
    RestauranteListView,
    RestauranteDetailView,
    RestauranteCreateView,
    RestauranteUpdateView,
    RestauranteDeleteView,
    ReservaListView,
    ReservaDetailView,
    ReservaCreateView,
    ReservaUpdateView,
    ReservaDeleteView,
    PagoListView,
    PagoDetailView,
    PagoCreateView,
    PagoUpdateView,
    PagoDeleteView,
)

router = DefaultRouter()

router.register(r'restaurantes', RestauranteViewSet)
router.register(r'sucursales', SucursalViewSet)
router.register(r'clientes', ClienteViewSet)
router.register(r'mesas', MesaViewSet)
router.register(r'estados-reserva', EstadoReservaViewSet)
router.register(r'reservas', ReservaViewSet)
router.register(r'metodos-pago', MetodoPagoViewSet)
router.register(r'pagos', PagoViewSet)

# Keep API routes first so matching endpoints continue to resolve to the router.
web_urlpatterns = [
    path("restaurantes/", RestauranteListView.as_view(), name="restaurante_list"),
    path("restaurantes/crear/", RestauranteCreateView.as_view(), name="restaurante_create"),
    path("restaurantes/<int:pk>/", RestauranteDetailView.as_view(), name="restaurante_detail"),
    path("restaurantes/<int:pk>/editar/", RestauranteUpdateView.as_view(), name="restaurante_update"),
    path("restaurantes/<int:pk>/eliminar/", RestauranteDeleteView.as_view(), name="restaurante_delete"),
    path("reservas/", ReservaListView.as_view(), name="reserva_list"),
    path("reservas/crear/", ReservaCreateView.as_view(), name="reserva_create"),
    path("reservas/<int:pk>/", ReservaDetailView.as_view(), name="reserva_detail"),
    path("reservas/<int:pk>/editar/", ReservaUpdateView.as_view(), name="reserva_update"),
    path("reservas/<int:pk>/eliminar/", ReservaDeleteView.as_view(), name="reserva_delete"),
    path("pagos/", PagoListView.as_view(), name="pago_list"),
    path("pagos/crear/", PagoCreateView.as_view(), name="pago_create"),
    path("pagos/<int:pk>/", PagoDetailView.as_view(), name="pago_detail"),
    path("pagos/<int:pk>/editar/", PagoUpdateView.as_view(), name="pago_update"),
    path("pagos/<int:pk>/eliminar/", PagoDeleteView.as_view(), name="pago_delete"),
    path("clientes/", ClienteListView.as_view(), name="cliente_list"),
    path("clientes/crear/", ClienteCreateView.as_view(), name="cliente_create"),
    path("clientes/<int:pk>/", ClienteDetailView.as_view(), name="cliente_detail"),
    path("clientes/<int:pk>/editar/", ClienteUpdateView.as_view(), name="cliente_update"),
    path("clientes/<int:pk>/eliminar/", ClienteDeleteView.as_view(), name="cliente_delete"),
]

api_urlpatterns = router.urls
urlpatterns = api_urlpatterns + web_urlpatterns