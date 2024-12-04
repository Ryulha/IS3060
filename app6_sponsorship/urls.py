from django.urls import path
from . import views

urlpatterns = [
    path('sponsorship/', views.sponsorship, name='sponsorship')
]