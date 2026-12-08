from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard_redirect),
    path('discover/', views.discover, name="discover"),
    path('discover/<str:search_terms>', views.search, name="search"),
    path('guide/', views.discover_redirect),
    path('guide/<int:country_id>', views.guide, name="guide"),
    path('news/', views.news, name="news"),
    path('my-checklist/', views.my_checklist, name="checklist"),
    path('my_checklist/', views.checklist_redirect),
    path('my checklist/', views.checklist_redirect),
    path('mychecklist/', views.checklist_redirect),
    path('checklist/', views.checklist_redirect),
    path('calendar/', views.calendar, name="calendar"),
    path('my-account/', views.settings, name="settings"),
    path('my_account', views.settings_redirect),
    path('my account', views.settings_redirect),
    path('myaccount', views.settings_redirect),
    path('account', views.settings_redirect),
    path('settings', views.settings_redirect),
]