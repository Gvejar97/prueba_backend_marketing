from django.urls import path
from . import views

urlpatterns = [
    path("campanas/", views.campana_list, name="campana_list"),
    path("campanas/nueva/", views.campana_create, name="campana_create"),
    path("campanas/<int:pk>/", views.campana_detail, name="campana_detail"), #
]