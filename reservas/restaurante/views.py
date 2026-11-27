from rest_framework import viewsets
from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import (
    CreateView,
    DeleteView,
    DetailView,
    ListView,
    UpdateView,
)

from .forms import ClienteForm, RestauranteForm, ReservaForm, PagoForm
from .models import (
    Restaurante,
    Sucursal,
    Cliente,
    Mesa,
    EstadoReserva,
    Reserva,
    MetodoPago,
    Pago
)

from .serializers import (
    RestauranteSerializer,
    SucursalSerializer,
    ClienteSerializer,
    MesaSerializer,
    EstadoReservaSerializer,
    ReservaSerializer,
    MetodoPagoSerializer,
    PagoSerializer
)


class RestauranteViewSet(viewsets.ModelViewSet):
    queryset = Restaurante.objects.all()
    serializer_class = RestauranteSerializer


class SucursalViewSet(viewsets.ModelViewSet):
    queryset = Sucursal.objects.all()
    serializer_class = SucursalSerializer


class ClienteViewSet(viewsets.ModelViewSet):
    queryset = Cliente.objects.all()
    serializer_class = ClienteSerializer


class MesaViewSet(viewsets.ModelViewSet):
    queryset = Mesa.objects.all()
    serializer_class = MesaSerializer


class EstadoReservaViewSet(viewsets.ModelViewSet):
    queryset = EstadoReserva.objects.all()
    serializer_class = EstadoReservaSerializer


class ReservaViewSet(viewsets.ModelViewSet):
    queryset = Reserva.objects.all()
    serializer_class = ReservaSerializer


class MetodoPagoViewSet(viewsets.ModelViewSet):
    queryset = MetodoPago.objects.all()
    serializer_class = MetodoPagoSerializer


class PagoViewSet(viewsets.ModelViewSet):
    queryset = Pago.objects.all()
    serializer_class = PagoSerializer
    
def inicio(request):
    return render(request, 'bienvenida.html')


class RestauranteListView(ListView):
    model = Restaurante
    template_name = "restaurante/restaurante_list.html"


class RestauranteDetailView(DetailView):
    model = Restaurante
    template_name = "restaurante/restaurante_detail.html"


class RestauranteCreateView(CreateView):
    model = Restaurante
    form_class = RestauranteForm
    template_name = "restaurante/restaurante_form.html"
    success_url = reverse_lazy("restaurante_list")


class RestauranteUpdateView(UpdateView):
    model = Restaurante
    form_class = RestauranteForm
    template_name = "restaurante/restaurante_form.html"
    success_url = reverse_lazy("restaurante_list")


class RestauranteDeleteView(DeleteView):
    model = Restaurante
    template_name = "restaurante/restaurante_confirm_delete.html"
    success_url = reverse_lazy("restaurante_list")


class ClienteListView(ListView):
    model = Cliente
    template_name = "restaurante/cliente_list.html"


class ClienteDetailView(DetailView):
    model = Cliente
    template_name = "restaurante/cliente_detail.html"


class ClienteCreateView(CreateView):
    model = Cliente
    form_class = ClienteForm
    template_name = "restaurante/cliente_form.html"
    success_url = reverse_lazy("cliente_list")


class ClienteUpdateView(UpdateView):
    model = Cliente
    form_class = ClienteForm
    template_name = "restaurante/cliente_form.html"
    success_url = reverse_lazy("cliente_list")


class ClienteDeleteView(DeleteView):
    model = Cliente
    template_name = "restaurante/cliente_confirm_delete.html"
    success_url = reverse_lazy("cliente_list")


class ReservaListView(ListView):
    model = Reserva
    template_name = "restaurante/reserva_list.html"


class ReservaDetailView(DetailView):
    model = Reserva
    template_name = "restaurante/reserva_detail.html"


class ReservaCreateView(CreateView):
    model = Reserva
    form_class = ReservaForm
    template_name = "restaurante/reserva_form.html"
    success_url = reverse_lazy("reserva_list")


class ReservaUpdateView(UpdateView):
    model = Reserva
    form_class = ReservaForm
    template_name = "restaurante/reserva_form.html"
    success_url = reverse_lazy("reserva_list")


class ReservaDeleteView(DeleteView):
    model = Reserva
    template_name = "restaurante/reserva_confirm_delete.html"
    success_url = reverse_lazy("reserva_list")


class PagoListView(ListView):
    model = Pago
    template_name = "restaurante/pago_list.html"


class PagoDetailView(DetailView):
    model = Pago
    template_name = "restaurante/pago_detail.html"


class PagoCreateView(CreateView):
    model = Pago
    form_class = PagoForm
    template_name = "restaurante/pago_form.html"
    success_url = reverse_lazy("pago_list")


class PagoUpdateView(UpdateView):
    model = Pago
    form_class = PagoForm
    template_name = "restaurante/pago_form.html"
    success_url = reverse_lazy("pago_list")


class PagoDeleteView(DeleteView):
    model = Pago
    template_name = "restaurante/pago_confirm_delete.html"
    success_url = reverse_lazy("pago_list")