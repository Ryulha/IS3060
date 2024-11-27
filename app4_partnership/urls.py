from django.urls import path
from . import views


urlpatterns = [
    path('app4_partnership/', views.app4_partnership, name = 'app4_partnership')
]