from django.shortcuts import render

# Create your views here.
def discover(request):
    return render(request, "base.html")

def guide(request):
    return render(request, "base.html")

def news(request):
    return render(request, "base.html")

def my_checklist(request):
    return render(request, "base.html")
