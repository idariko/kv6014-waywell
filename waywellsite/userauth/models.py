from django.utils.translation import gettext_lazy as _
from django.contrib.auth.models import AbstractUser
from django.db.models.fields import DateField, EmailField, TextField
from datetime import date

from .managers import CustomUserManager

# Create your models here.

class User(AbstractUser):
    username = None
    email = EmailField(_("Email address"), unique=True)
    name = TextField(_("Full name"))
    join_date = DateField(_("Date"), default=date.today)

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = []

    objects = CustomUserManager()

    def __str__(self):
        return self.email