from django.urls import path
from . import views

urlpatterns = [
    path('post/', views.post, name='post'),
    path('accomodation/', views.accomodation, name='accomodation'),
    path('beauty/', views.beauty, name='beauty'),
    path('ninetree/', views.ninetree, name='ninetree'),
    path('bhab/', views.bhab, name='bhab'),
    path('sidmool/', views.sidmool, name='sidmool'),
]