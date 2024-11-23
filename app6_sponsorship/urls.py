from django.urls import path
from . import views

urlpatterns = [
    path('app6_sponsorship/', views.app6_sponsorship, name='app6_sponsorship')
]