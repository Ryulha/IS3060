from django.shortcuts import render
from django.http import HttpResponse
from django.template import loader


# Create your views here.
def post(request):
    return render(request, 'post.html')

def accomodation(request):
    return render(request, 'accomodation.html')

def beauty(request):
    return render(request, 'beauty.html')

def ninetree(request):
    return render(request, 'ninetree.html')

def bhab(request):
    return render(request, 'bhab.html')

def sidmool(request):
    return render(request, 'sidmool.html')