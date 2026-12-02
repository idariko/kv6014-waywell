from django.urls import path
from . import views
from .forms import CustomLoginForm
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.login_redirect, name="login_redirect"),
    path('login/',
         auth_views.LoginView.as_view(template_name="login.html",
                                      extra_context={"title": "Login"},
                                      authentication_form=CustomLoginForm),
         name="login"),
    path('signup/', views.signup, name="signup"),
]