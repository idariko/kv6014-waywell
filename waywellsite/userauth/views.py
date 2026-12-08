from django.shortcuts import render
from django.contrib.auth import authenticate, login, logout
from django.shortcuts import redirect
from django.core.exceptions import BadRequest
from django.views.decorators.debug import sensitive_variables, sensitive_post_parameters
from django.views.decorators.csrf import csrf_protect, requires_csrf_token
from .models import User
from django.core.exceptions import ValidationError
from django.contrib.auth.password_validation import MinimumLengthValidator, CommonPasswordValidator, UserAttributeSimilarityValidator
from .validators import SpecialPasswordValidator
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

                return render(request, "auth/login.html", context={
                    "title": "Login",
                    "form": form,
                })
    else:
        form = forms.LoginForm()

    return render(request, "auth/login.html", context= {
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

            # check passwords match
            if password != password_confirm:
                form.set_passwords_dont_match_true()
                invalid_input = True

            # check for weak password
            try:
                SpecialPasswordValidator().validate(password)
            except ValidationError:
                form.set_password_problem_true("alphanumeric_only")

            try:
                MinimumLengthValidator().validate(password)
            except ValidationError:
                form.set_password_problem_true("too_short")

            try:
                CommonPasswordValidator().validate(password)
            except ValidationError:
                form.set_password_problem_true("common")

            if invalid_input or form.password_invalid:
                return render(request, "auth/signup.html", context = {
                    "title": "Sign up",
                    "form": form,
                })
            else:
                request.session["verify_email"] = email
                User.objects.create_user(email, name, password)

                return redirect("verify")

    else:
        form = forms.SignUpForm()

    return render(request, "auth/signup.html", context = {
        "title": "Sign up",
        "form": form,
    })

def verify(request):
    if not request.session.has_key("verify_email"):
        raise BadRequest("Invalid request")

    email = request.session["verify_email"]

    if request.method == "POST":
        form = forms.VerifyForm(request.POST)

        if form.is_valid():
            assert len(User.objects.filter(email = email)) == 1 # there should only be 1 account per email

            user = User.objects.filter(email = email)[0]
            user.set_active()

            return redirect("signup_success")
    else:
        form = forms.VerifyForm()

    email_verif = f"{email[0]}***@{email.split('@')[1]}"

    return render(request, "auth/verify.html", context = {
        "title": "Verify",
        "form": form,
        "email": email_verif
    })

def signup_success(request):
    if not request.session.has_key("verify_email"):
        raise BadRequest("Invalid request")

    request.session.delete("verify_email")

    return render(request, "auth/signup_success.html", context = {
        "title": "Sign up",
    })

def logout_user(request):
    logout(request)

    return redirect("login")