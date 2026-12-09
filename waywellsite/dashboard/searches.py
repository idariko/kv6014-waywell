from .expressions import DaitchMokotoff, Levenshtein
from django.db.models import F, Value
from django.db.models.functions import Upper

def deep_search_text_field(target_model, field_name, search_terms, max_dist = 2, strict = False):
    """
    Performs a full search of the given text field in the given model, attempting to take into account potential misspellings and mildly different alternative spellings.
    """

    if strict:
        results = target_model.objects.none()
    else:
        results = target_model.objects.annotate(search=F(field_name)).filter(search__contains=search_terms)

    results = results | target_model.objects.annotate(valid_spellings=DaitchMokotoff(F(field_name))
                                                 ).filter(valid_spellings__overlap=DaitchMokotoff(Value(search_terms)))
    results = results | target_model.objects.filter(country_name__trigram_word_similar=search_terms)
    results = results | target_model.objects.annotate(
        dist=Levenshtein(Upper(F(field_name)), Upper(Value(search_terms)), Value(2))
        ).filter(dist__lte=max_dist)

    return results