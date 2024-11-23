from django.urls import path
from . import views

urlpatterns = [
    path('app2_login/',views.app2_login, name='app2_login')
]