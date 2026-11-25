from django.shortcuts import get_object_or_404, get_list_or_404, render
from .models import Country
from .forms import SearchForm
from django.views.decorators.csrf import csrf_protect
from django.http import HttpResponseRedirect
from django.urls import reverse
from django.shortcuts import redirect
from django.contrib.postgres.search import SearchVector


# Create your views here.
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
        vector = SearchVector("country_name")
        results = Country.objects.annotate(search=vector).filter(search=search_terms)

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
    return render(request, "base_dashboard.html", context={
        "title": "News",
    })

def my_checklist(request):
    return render(request, "base_dashboard.html", context={
        "title": "My Checklist",
    })

def calendar(request):
    return render(request, "base_dashboard.html", context={
        "title": "My Calendar",
    })
