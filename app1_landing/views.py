from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def app1_landing(request):
    return render(request,'landing.html')