from django.contrib.postgres.operations import CreateExtension
from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ("dashboard", "0002_trigram"),
    ]

    operations = [
        CreateExtension(name="fuzzystrmatch"),
    ]