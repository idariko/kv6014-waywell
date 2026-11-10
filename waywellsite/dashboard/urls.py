from django.urls import path
from . import views

urlpatterns = [
    path('', views.discover),
    path('discover/', views.discover),
    path('guide/', views.guide),
    path('news/', views.news),
    path('my_checklist/', views.my_checklist)
]