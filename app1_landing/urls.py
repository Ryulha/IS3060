from django.urls import path
from . import views

urlpatterns = [
    path('app1_landing/', views.app1_landing, name='app1_landing'),
    path('', views.app1_landing, name='app1_landing'),
]