from django.contrib.postgres.fields import ArrayField
from django.db.models.expressions import Func
from django.db.models.fields import IntegerField, TextField

class DaitchMokotoff(Func):
    function = "daitch_mokotoff"
    output_field = ArrayField(TextField())

class Levenshtein(Func):
    function = "levenshtein_less_equal"
    output_field = IntegerField()