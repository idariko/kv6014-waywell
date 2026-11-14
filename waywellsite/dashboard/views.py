from django.shortcuts import render

# Create your views here.
def discover(request):
    return render(request, "discover.html", context={
        "title":"Discover",
    })

def guide(request):
    return render(request, "guide.html", context={
        "title":"Guide",
    })

def news(request):
    return render(request, "base_dashboard.html", context={
        "title": "News",
    })

def my_checklist(request):
    return render(request, "base_dashboard.html", context={
        "title": "My Checklist",
    })
