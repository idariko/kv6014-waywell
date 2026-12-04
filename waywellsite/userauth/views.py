from django.shortcuts import render
from django.contrib.auth import authenticate, login, logout
from django.shortcuts import redirect
from django.views.decorators.debug import sensitive_variables, sensitive_post_parameters
from django.views.decorators.csrf import csrf_protect
from .models import User
from . import forms

# Create your views here.
def login_redirect(request):
    return redirect("login")

@sensitive_post_parameters()
@csrf_protect
def user_login(request):
    if request.user.is_authenticated:
        return redirect("checklist")

    if request.method == "POST":
        form = forms.LoginForm(request.POST)

        if form.is_valid():
            email, password = form.clean_input()

            user = authenticate(request, username=email, password=password)

            if user is not None:
                login(request, user)
                return redirect("checklist")
            else:
                form.set_invalid_flag_true()

                return render(request, "login.html", context={
                    "title": "Login",
                    "form": form,
                })
    else:
        form = forms.LoginForm()

    return render(request, "login.html", context= {
        "title": "Login",
        "form": form,
    })

@sensitive_post_parameters()
@csrf_protect
def signup(request):
    if request.user.is_authenticated:
        return redirect("checklist")

    if request.method == "POST":
        form = forms.SignUpForm(request.POST)

        if form.is_valid():
            name, email, password, password_confirm = form.clean_input()
            invalid_input = False

            # check if email is already in use
            if User.objects.filter(email=email).exists():
                form.set_already_exists_true()
                invalid_input = True

            if password != password_confirm:
                form.set_passwords_dont_match_true()
                invalid_input = True

            if invalid_input:
                return render(request, "signup.html", context = {
                    "title": "Sign up",
                    "form": form,
                })
            else:
                # create account
                User.objects.create_user(email, name, password)

                # redirect to a little success page and prompt the user to log in
                return redirect("signup_success")

    else:
        form = forms.SignUpForm()

    return render(request, "signup.html", context = {
        "title": "Sign up",
        "form": form,
    })

def signup_success(request):
    return render(request, "signup_success.html", context = {
        "title": "Sign up",
    })

def logout_user(request):
    logout(request)

    return redirect("login")