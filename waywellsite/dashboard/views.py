from django.shortcuts import get_object_or_404, get_list_or_404, render
from .models import Country
from .forms import SearchForm
from django.urls import reverse
from django.shortcuts import redirect
from .expressions import DaitchMokotoff, Levenshtein
from django.db.models import F, Value
from django.db.models.functions import Upper
from django.views.decorators.csrf import csrf_protect
from django.contrib.auth.decorators import login_required

# Create your views here.
def dashboard_redirect(request):
    return redirect("discover")

@csrf_protect
def discover(request):
    if request.method == "POST":
        form = SearchForm(request.POST)

        if form.is_valid():
            # redirect to search
            search_terms = form.clean_search_terms()

            return redirect("search", search_terms)
    else:
        form = SearchForm()

    return render(request, "discover.html", context={
        "title":"Discover",
        "form": form,
    })

@csrf_protect
def search(request, search_terms):
    if request.method == "POST":
        form = SearchForm(request.POST)

        if form.is_valid():
            # perform the search
            search_terms = form.clean_search_terms()

            return redirect("search", search_terms)
    else:
        # attempting to cover as much ground as possible (questionable efficiency)
        print(f"PRINT: User input: {search_terms}")

        results = Country.objects.annotate(search=F("country_name")).filter(search__contains=search_terms)
        results = results | Country.objects.annotate(valid_spellings=DaitchMokotoff(F("country_name"))
                                                               ).filter(valid_spellings__overlap=DaitchMokotoff(Value(search_terms)))
        results = results | Country.objects.filter(country_name__trigram_word_similar=search_terms)
        results = results | Country.objects.annotate(dist=Levenshtein(Upper(F("country_name")), Upper(Value(search_terms)), Value(2))
                                           ).filter(dist__lte=2)

        print(f"PRINT: Found {len(results)} result/s")

        form = SearchForm()

    return render(request, "search.html", context={
        "title":f"Search results for {search_terms}",
        "search_terms": search_terms,
        "form": form,
        "results": results,
    })

def guide(request, country_id):
    c = get_object_or_404(Country, pk=country_id) # raises 404 if object doesn't exist
    country_name = c.country_name

    # get correct image
    file_safe_name = country_name.lower().replace(" ", "-")
    static_filepath = f"images/locations/{file_safe_name}.jpg"

    return render(request, "guide.html", context={
        "title":"Guide",
        "country_name": country_name,
        "static_filepath": static_filepath,
    })

def news(request):
    return render(request, "news.html", context={
        "title": "Worldwide emergencies",
    })

@login_required(login_url="/auth/login/")
def my_checklist(request):
    return render(request, "my_checklist.html", context={
        "title": "My Checklist",
    })

@login_required(login_url="/auth/login/")
def checklist_redirect(request):
    return redirect("checklist")

@login_required(login_url="/auth/login/")
def calendar(request):
    return render(request, "calendar.html", context={
        "title": "Calendar",
    })