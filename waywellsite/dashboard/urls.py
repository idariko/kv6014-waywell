from django.urls import path
from . import views

urlpatterns = [
    path('', views.discover),
    path('discover/', views.discover, name="discover"),
    path('discover/<str:search_terms>', views.search, name="search"),
    path('guide/<int:country_id>', views.guide, name="guide"),
    path('news/', views.news, name="news"),
    path('my-checklist/', views.my_checklist, name="checklist"),
    path('calendar/', views.calendar, name="calendar"),
]