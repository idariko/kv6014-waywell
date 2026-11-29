from django.db.models import TextField, Model, Index
from django.contrib.postgres.fields import ArrayField
from django.db.models.functions import Upper
from django.db.models import F, Value

# Create your models here.
# currently a dummy database for setting up guide search functionality, this is expected to change

class Country(Model):
    def __str__(self):
        return self.country_name

    class Meta:
        indexes = [
            Index(
                Upper(F("country_name")),
                name="country_name_upper_idx",
            ),
        ]

    country_name = TextField(db_index=True)  # shows as the title on guide and search results

