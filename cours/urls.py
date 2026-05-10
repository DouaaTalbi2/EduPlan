#from django.contrib import admin
from django.urls import path
from cours import views

urlpatterns = [
    path("", views.index),
    path("professeur", views.listProf),
    path("groupe", views.listGrp),
    path("<int:cour_id>/", views.detail),
]