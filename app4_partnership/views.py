from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def app4_partnership(request):
    return render(request, 'partnership.html')