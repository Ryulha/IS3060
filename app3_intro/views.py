from django.shortcuts import render
from django.http import HttpResponse
from django.template import loader

# Create your views here.
def app3_intro(request):
    return render(request, 'intro.html')