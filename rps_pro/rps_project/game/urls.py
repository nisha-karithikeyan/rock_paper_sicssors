from django.urls import path
from . import views

urlpatterns = [
    path('', views.rps_game, name='rps_game'),
]
