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

trip_dest = {
    "id": 2,
    "country": "Sri Lanka",
    "city": "Galle",
    "date": "12-26 Jan 2027",
    "nights": "14",
    "travelers": "1",
}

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

    return render(request, "dashboard/discover.html", context={
        "title":"Discover",
        "form": form,
        "guide_previews": [  # hardcoded for now. will change to pick randomly from the dataset
            ("Japan", "images/locations/japan.jpg",
             "A morning view of autumn trees, a distant cityscape, and traditional Japanese buildings.",
             "City adventures and beach escapes.", 2),
            ("Malaysia", "images/locations/malaysia.jpg", "A line of rowing boats in a river",
             "Coastal days and colourful city streets.", 3),
            ("Vietnam", "images/locations/vietnam.jpg",
             "A distant daytime view of vibrant turquoise waters and its accompanying dock.",
             "Tropical beaches and historical venues.", 4)],
        "trip_dest": trip_dest,
    })

def discover_redirect(request):
    return redirect("discover")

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

    return render(request, "dashboard/search.html", context={
        "title":f"Search results for {search_terms}",
        "search_terms": search_terms,
        "form": form,
        "results": results,
        "trip_dest": trip_dest,
    })

def guide(request, country_id):
    c = get_object_or_404(Country, pk=country_id) # raises 404 if object doesn't exist
    country_name = c.country_name

    # get correct image
    file_safe_name = country_name.lower().replace(" ", "-")
    static_filepath = f"images/locations/{file_safe_name}.jpg"

    return render(request, "dashboard/guide.html", context={
        "title":"Guide",
        "country_name": country_name,
        "static_filepath": static_filepath,
        "trip_dest": trip_dest,
    })

def news(request):
    return render(request, "dashboard/news.html", context={
        "title": "Worldwide emergencies",
        "sources": [('language', 'Global public health', 'WHO Disease Outbreak News',
                     'Official reports on public-health events worldwide. Check publication dates and location details.',
                     'https://www.who.int/emergencies/disease-outbreak-news'),
                    ('health_and_safety', 'Destination health notices', 'CDC Travelers’ Health',
                     'Review destination pages and travel health notices for the countries on your full itinerary.',
                     'https://wwwnc.cdc.gov/travel'),
                    ('account_balance', 'Local emergency information', 'Destination authorities & your embassy',
                     'Verify local emergency contacts, access to care and official safety instructions. UK travel advice is linked here; check your own embassy if applicable.',
                     'https://www.gov.uk/foreign-travel-advice')],
        "trip_dest": trip_dest,
    })

@login_required(login_url="/auth/login/")
def my_checklist(request):
    return render(request, "dashboard/my_checklist.html", context={
        "title": "My Checklist",
        "trip_dest": trip_dest,
        "groups": [
        ('documents', 'description', 'Documents & peace of mind', [('passport','Passport & travel documents','Copies saved securely, online and offline.', True),('insurance','Travel medical insurance','Check activities, care and evacuation cover.', True),('contacts','Emergency contacts','Save local services, insurer and embassy.', False)]),
        ('clinician','stethoscope','Your clinician, your plan',[('records','Gather your health records','Vaccine history and current medication list.', True),('consultation','Book a pre-travel consultation','Aim for 4–6 weeks before departure.', False),('vaccines','Review clinician-advised vaccines','Confirm a personal plan and timing.', False),('antibiotics','Review clinician-advised antibiotics and other creams','Confirm a personal plan and timing.', False)]),
        ('medicines','medical_services','Medicines & first aid',[('firstaid','Pack a first-aid kit','Dressings, antiseptic and rehydration supplies.', True),('prescriptions','Prepare regular prescriptions','Original packaging and prescription copies.', False),('rules','Check medication travel rules','Verify import and storage requirements.', False)]),
        ('prevention','verified_user','Everyday prevention',[('sun','Pack sun & bite protection','Sunscreen, repellent and covering layers.', True),('food','Plan safer food & water','Hand hygiene and safe drinking water.', False),('advice','Recheck official health advice','CDC, WHO and destination authorities.', False)])
      ],
    })

@login_required(login_url="/auth/login/")
def checklist_redirect(request):
    return redirect("checklist")

@login_required(login_url="/auth/login/")
def calendar(request):
    return render(request, "dashboard/calendar.html", context={
        "title": "Calendar",
        "trip_dest": trip_dest,
    })

@login_required(login_url="/auth/login/")
def settings(request):
    return render(request, "dashboard/settings.html", context={
        "title": "My Account",
        "trip_dest": trip_dest,
    })

@login_required(login_url="/auth/login/")
def settings_redirect(request):
    return redirect("settings.html")