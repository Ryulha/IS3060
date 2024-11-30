from django.urls import path
from . import views


urlpatterns = [
    path('partnership/', views.partnership, name = 'partnership')
]