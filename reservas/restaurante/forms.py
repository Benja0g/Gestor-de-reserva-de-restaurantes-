from django import forms

from .models import Cliente, Restaurante, Reserva, Pago


class RestauranteForm(forms.ModelForm):
    class Meta:
        model = Restaurante
        fields = ["nombre", "descripcion", "telefono"]
        widgets = {
            "nombre": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Nombre del restaurante",
                }
            ),
            "descripcion": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "placeholder": "Descripción del restaurante",
                    "rows": 3,
                }
            ),
            "telefono": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Teléfono del restaurante",
                }
            ),
        }


class ClienteForm(forms.ModelForm):
    class Meta:
        model = Cliente
        fields = ["nombre", "correo", "telefono"]
        widgets = {
            "nombre": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Nombre completo",
                }
            ),
            "correo": forms.EmailInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Correo electrónico",
                }
            ),
            "telefono": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Teléfono",
                }
            ),
        }


class ReservaForm(forms.ModelForm):
    class Meta:
        model = Reserva
        fields = [
            "cliente",
            "mesa",
            "estado",
            "fecha",
            "hora",
            "cantidad_personas",
        ]
        widgets = {
            "cliente": forms.Select(attrs={"class": "form-control"}),
            "mesa": forms.Select(attrs={"class": "form-control"}),
            "estado": forms.Select(attrs={"class": "form-control"}),
            "fecha": forms.DateInput(
                format="%Y-%m-%d",
                attrs={
                    "class": "form-control",
                    "type": "date",
                    "placeholder": "AAAA-MM-DD",
                },
            ),
            "hora": forms.TimeInput(
                format="%H:%M",
                attrs={
                    "class": "form-control",
                    "type": "time",
                    "placeholder": "HH:MM",
                },
            ),
            "cantidad_personas": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Cantidad de personas",
                }
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["cliente"].empty_label = "Seleccione un cliente"
        self.fields["mesa"].empty_label = "Seleccione una mesa"
        self.fields["estado"].empty_label = "Seleccione un estado"


class PagoForm(forms.ModelForm):
    class Meta:
        model = Pago
        fields = ["reserva", "metodo_pago", "monto", "fecha_pago"]
        widgets = {
            "reserva": forms.Select(attrs={"class": "form-control"}),
            "metodo_pago": forms.Select(attrs={"class": "form-control"}),
            "monto": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "step": "0.01",
                    "placeholder": "Monto del pago",
                }
            ),
            "fecha_pago": forms.DateInput(
                format="%Y-%m-%d",
                attrs={
                    "class": "form-control",
                    "type": "date",
                },
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["reserva"].empty_label = "Seleccione una reserva"
        self.fields["metodo_pago"].empty_label = "Seleccione un método de pago"
