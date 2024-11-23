from django.urls import path
from . import views

urlpatterns = [
    path('app5_post/', views.app5_post, name='app5_post')
]