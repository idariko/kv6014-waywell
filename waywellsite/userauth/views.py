from django.shortcuts import render
from django.contrib.auth import authenticate, login, get_user_model
from django.shortcuts import redirect
from django.views.decorators.debug import sensitive_variables, sensitive_post_parameters
from django.views.decorators.csrf import csrf_protect

# Create your views here.
def login_redirect(request):
    return redirect("login")

@sensitive_post_parameters()
@csrf_protect
def login(request):
    if request.user.is_authenticated:
        return redirect("checklist")

    if request.method == "POST":

        username = request.POST["username"]
        password = request.POST["password"]
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect("checklist")
        else:
            return render(request, "login.html", context={
                "title": "Login",
            })
    else:
        pass

    return render(request, "login.html", context= {
        "title": "Login",
    })

@sensitive_post_parameters()
@csrf_protect
def signup(request):
    if request.user.is_authenticated:
        return redirect("checklist")

    return render(request, "signup.html", context= {
        "title": "Sign up",
    })