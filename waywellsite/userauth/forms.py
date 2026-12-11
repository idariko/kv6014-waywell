from django.contrib.auth.forms import UserCreationForm, UserChangeForm
from django.forms import Form, CharField, TextInput, PasswordInput, EmailField, EmailInput, BooleanField, CheckboxInput
from .models import User


class LoginForm(Form):
    def clean_input(self):
        data = (self.cleaned_data["email"], self.cleaned_data["password"])

        return data

    def set_invalid_flag_true(self):
        self.invalid = True

    email = EmailField(label="Email", widget=EmailInput(attrs={"class": "form-control mb-3 bg-white"}))
    password = CharField(label="Password", widget=PasswordInput(attrs={"class": "form-control mb-3 bg-white"}))
    invalid = False # if login fails due to user not existing

class SignUpForm(Form):
    def clean_input(self):
        data = (self.cleaned_data["name"],
                self.cleaned_data["email"],
                self.cleaned_data["password"],
                self.cleaned_data["password_confirm"],)

        return data

    def set_already_exists_true(self):
        self.already_exists = True

    def set_passwords_dont_match_true(self):
        self.passwords_dont_match = True

    def set_password_problem_true(self, problem):
        self.password_problems[problem] = True
        self.password_invalid = True

    name = CharField(label="Full name", widget=TextInput(attrs={"class": "form-control mb-3 bg-white"}))
    email = EmailField(label="Email", widget=EmailInput(attrs={"class": "form-control mb-3 bg-white"}))
    password = CharField(label="Password", widget=PasswordInput(attrs={"class": "form-control mb-3 bg-white"}))
    password_confirm = CharField(label="Confirm password", widget=PasswordInput(attrs={"class": "form-control mb-3 bg-white"}))
    agree_check = BooleanField(label="", widget=CheckboxInput(attrs={"class": "form-check-input mb-3"}))

    already_exists = False # flag true if an account already exists with that email
    passwords_dont_match = False # flag true if password and password_confirm don't match
    password_invalid = False # flag true if password fails any of the checks
    password_problems = {
        "too_short": False,
        "too_similar": False,
        "common": False,
        "alphanumeric_only": False,
    }

class VerifyForm(Form):
    def clean_input(self):
        return self.cleaned_data["code"]

    code = CharField(label="Verification Code", widget=TextInput(attrs={"class": "form-control mb-3 bg-white"}))

class NameChangeForm(Form):
    def clean_input(self):
        return self.cleaned_data["new_name"]

    def set_success_true(self):
        self.success = True

    new_name = CharField(label="New name", widget=TextInput(attrs={"class": "form-control mb-3 bg-white"}))
    success = False

class PasswordChangeForm(Form):
    def clean_input(self):
        return (self.cleaned_data["current_password"],
                self.cleaned_data["new_password"],
                self.cleaned_data["new_password_confirm"],)

    def set_password_incorrect_true(self):
        self.password_incorrect = True

    def set_passwords_dont_match_true(self):
        self.passwords_dont_match = True

    def set_password_problem_true(self, problem):
        self.password_problems[problem] = True
        self.password_invalid = True

    def set_success_true(self):
        self.success = True

    current_password = CharField(label="Current password", widget=PasswordInput(attrs={"class": "form-control mb-3 bg-white"}))
    new_password = CharField(label="New password", widget=PasswordInput(attrs={"class": "form-control mb-3 bg-white"}))
    new_password_confirm = CharField(label="Confirm password", widget=PasswordInput(attrs={"class": "form-control mb-3 bg-white"}))

    password_incorrect = False # flag true if the current password is incorrect
    passwords_dont_match = False  # flag true if password and password_confirm don't match
    password_invalid = False  # flag true if password fails any of the checks
    password_problems = {
        "too_short": False,
        "too_similar": False,
        "common": False,
        "alphanumeric_only": False,
    }
    success = False # flag true upon successful change

# for admin site
class CustomUserCreationForm(UserCreationForm):
    class Meta:
        model = User
        fields = ("email", "name")


class CustomUserChangeForm(UserChangeForm):
    class Meta:
        model = User
        fields = ("email", "name")
