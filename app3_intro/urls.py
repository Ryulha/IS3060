from django.urls import path
from . import views

urlpatterns = [
    path('app3_intro/', views.app3_intro, name='app3_intro')
]