from django.db import models

# Create your models here.
# currently a dummy database for setting up guide search functionality, this is expected to change

class Country(models.Model):
    def __str__(self):
        return self.country_name

    country_name = models.CharField(max_length=64)
