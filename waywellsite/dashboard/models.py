from django.db.models import TextField, DateField, ForeignKey, CASCADE, Model, Index
from django.contrib.postgres.fields import ArrayField
from django.db.models.functions import Upper
from django.db.models import F, Value
from django.conf import settings

# Create your models here.
class Country(Model):
    def __str__(self):
        return self.country_name

    class Meta:
        indexes = [
            Index(
                Upper(F("country_name")),
                name="country_name_upper_idx",
            ),
            Index(
                Upper(F("alt_name")),
                name="alt_name_upper_idx",
            ),
        ]

    country_name = TextField(db_index=True)  # shows as the title on guide and search results
    alt_name = TextField(db_index=True, null=True) # used for searching, may be null/blank

class Trip(Model):
    def __str__(self):
        return f"country_id: {self.country_id}, start_date: {self.start_date}, end_date: {self.end_date}"

    country_id = ForeignKey(settings.AUTH_USER_MODEL, CASCADE)
    start_date = DateField()
    end_date = DateField()

class UserTrips(Model):
    def __str__(self):
        return f"user_id: {self.user_id}, trip_id: {self.trip_id}"

    user_id = ForeignKey(settings.AUTH_USER_MODEL, CASCADE)
    trip_id = ForeignKey(Trip, CASCADE)
