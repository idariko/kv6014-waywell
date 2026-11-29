from django.shortcuts import render
from django.views.decorators.debug import sensitive_variables, sensitive_post_parameters
from django.views.decorators.csrf import csrf_protect

# Create your views here.
@sensitive_post_parameters()
@csrf_protect
def login(request):
    return render(request, "login.html", context= {
        "title": "Login",
    })

@sensitive_post_parameters()
@csrf_protect
def signup(request):
    return render(request, "signup.html", context= {
        "title": "Sign up",
    })
