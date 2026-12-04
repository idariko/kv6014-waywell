from django.urls import path, include
from django.contrib import admin
from . import views

urlpatterns = [
    path('', views.home, name="index"),
    path('auth/', include("userauth.urls"), name="auth"),
    path('dashboard/', include("dashboard.urls"), name="dashboard"),
    path('admin/', admin.site.urls),
]