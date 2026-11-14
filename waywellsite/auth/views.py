from django.shortcuts import render

# Create your views here.
def login(request):
    return render(request, "login.html", context= {
        "title": "Login",
    })

def signup(request):
    return render(request, "signup.html", context= {
        "title": "Sign up",
    })
