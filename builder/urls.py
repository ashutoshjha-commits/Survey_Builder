from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("api/options/", views.options_api, name="options-api"),
    path("api/eci/districts/<str:state_code>/", views.eci_districts, name="eci-districts"),
    path("api/eci/constituencies/", views.eci_constituencies, name="eci-constituencies"),
]
