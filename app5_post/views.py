from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def app5_post(request):
    return render(request, 'post.html')