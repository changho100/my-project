## pm/urls.py

from django.urls import path
from . import views

app_name = 'pm'

urlpatterns = [
    path('', views.index, name='index'),
]
