from django.urls import path
from . import views
from django.contrib.auth.views import LogoutView

urlpatterns = [
    path('', views.login_redirect, name="login_redirect"),
    path('login/', views.user_login, name="login"),
    path('signup/', views.signup, name="signup"),
    path('verify/', views.verify, name="verify"),
    path('signup/success/', views.signup_success, name="signup_success"),
    path('logout/', views.logout_user, name="logout"),
]