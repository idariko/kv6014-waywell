from .models import Country
from .expressions import DaitchMokotoff, Levenshtein
from django.db.models import F, Value
from django.db.models.functions import Upper

def search_country_name(search_terms):
    results = Country.objects.annotate(search=F("country_name")).filter(search__contains=search_terms)
    results = results | Country.objects.annotate(valid_spellings=DaitchMokotoff(F("country_name"))
                                                 ).filter(valid_spellings__overlap=DaitchMokotoff(Value(search_terms)))
    results = results | Country.objects.filter(country_name__trigram_word_similar=search_terms)
    results = results | Country.objects.annotate(
        dist=Levenshtein(Upper(F("country_name")), Upper(Value(search_terms)), Value(2))
        ).filter(dist__lte=2)

    return results