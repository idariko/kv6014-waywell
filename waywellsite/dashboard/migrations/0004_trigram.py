from django.db import migrations, models
from django.contrib.postgres.operations import TrigramExtension



class Migration(migrations.Migration):

    initial = True

    dependencies = [
        ('dashboard', '0003_alter_country_country_name_and_more')
    ]

    operations = [
        TrigramExtension()
    ]