from django.db import migrations, models
from django.contrib.postgres.operations import TrigramExtension



class Migration(migrations.Migration):

    initial = True

    dependencies = [
        ('dashboard', '0001_initial')
    ]

    operations = [
        TrigramExtension()
    ]