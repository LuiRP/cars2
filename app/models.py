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
    email = models.EmailField(_("Correo electrónico"), max_length=255)

    def __str__(self):
        return f"{self.full_name} {self.id_type}-{self.id_number}"
