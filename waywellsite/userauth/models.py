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

    def set_active(self):
        self.is_active = True
        self.save()

    def set_inactive(self):
        self.is_active = False
        self.save()

    def set_email(self, new_email):
        self.email = new_email
        self.save()

    def set_name(self, new_name):
        self.name = new_name
        self.save()

    def change_password(self, new_pass):
        user = self
        user.set_password(new_pass)
        user.save()