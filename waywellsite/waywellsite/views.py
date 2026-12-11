from django.shortcuts import render
from django.shortcuts import redirect

# Create your views here.
def home(request):
    if request.user.is_authenticated:
        return redirect("checklist")

    return render(request, "index.html", context={
        "title": "waywell",
    })


