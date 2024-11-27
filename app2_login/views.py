from django.shortcuts import render
from django.http import HttpResponse
from django.template import loader

# Create your views here.
def app2_login(request):
    return render(request, 'login.html')