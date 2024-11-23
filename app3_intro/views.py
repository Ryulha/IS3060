from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def app3_intro(request):
    return render(request, 'intro.html')