from django.contrib.auth.models import AbstractUser
from django.core.exceptions import ValidationError
from django.core.validators import RegexValidator
from django.utils.translation import gettext as _
from django.db import models


# Create your models here.
class CustomUser(AbstractUser):
    pass


class Client(models.Model):
    class IdTypeChoices(models.TextChoices):
        CEDULA_NACIONAL = "V", "Cédula de identidad nacional"
        CEDULA_EXTRANJERA = "E", "Cédula de identidad extranjera"
        RIF_JURIDICO = "J", "RIF jurídico"
        PASAPORTE = "P", "Pasaporte"

    full_name = models.CharField(("Nombre"), max_length=150)
    id_type = models.CharField(
        _("Tipo de documento"),
        choices=IdTypeChoices,
        default=IdTypeChoices.CEDULA_NACIONAL,
        max_length=50,
    )
    id_number = models.CharField(
        _("Cedula de identidad"),
        max_length=150,
        validators=[
            RegexValidator(
                regex="^[0-9]*$",
                message=_("Introduzca una cedula de identidad válida."),
                code="invalid",
            )
        ],
    )
    phone_number = models.CharField(
        _("Número de teléfono"),
        max_length=15,
        validators=[
            RegexValidator(
                regex="^[0-9]*$",
                message=_("Introduzca un número de teléfono válido."),
                code="invalid",
            )
        ],
    )
    email = models.EmailField(
        _("Correo electrónico"), max_length=255, blank=True, null=True
    )

    def __str__(self):
        return f"{self.full_name} {self.id_type}-{self.id_number}"


class Car(models.Model):
    class State(models.TextChoices):
        ready = "ready", "Listo para ser recogido"
        not_ready = "not_ready", "Se le estan realizando arreglos"

    client = models.ForeignKey(
        "app.Client", verbose_name=_("Cliente"), on_delete=models.PROTECT
    )
    description = models.TextField(_("Descripción basica del auto"))
    license_plate = models.CharField(_("Número de placa"), max_length=50)
    ready = models.CharField(
        _("Estado del vehiculo en el taller"),
        choices=State,
        default=State.not_ready,
        max_length=50,
    )


class Task(models.Model):
    car = models.ForeignKey(
        "app.Car", verbose_name=_("Vehiculo"), on_delete=models.CASCADE
    )
    description = models.TextField(_("Descripción de la tarea"))
    done = models.BooleanField(_("Completado"))
    completion_date = models.DateTimeField(
        _("Fecha de completación de la tarea"), auto_now=False, auto_now_add=False
    )


class Image(models.Model):
    car = models.ForeignKey(
        "app.Car", verbose_name=_("Vehiculo"), on_delete=models.CASCADE
    )
    image_url = models.ImageField(
        _("Imagen"),
        upload_to=None,
        height_field=None,
        width_field=None,
        max_length=None,
    )
    description = models.TextField(_("Descripción de la imagen"))
