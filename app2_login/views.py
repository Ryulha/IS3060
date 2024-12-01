from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.template import loader
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.forms import UserCreationForm


# Create your views here.
def login(request):
    if request.method=='POST' :
        form = AuthenticationForm(request, data = request.POST) 
        if form.is_valid() :
            auth_login(request, form.get_user())
            return redirect('landing') 
    else :
        form = AuthenticationForm()

    context = {
        'form' : form,
    }
    return render(request, 'login.html', context)


def signup(request) :
    if request.method== "POST" :
        form = UserCreationForm(request.POST)
        if form.is_valid() :
            user = form.save()
            auth_login(request, user)
            return redirect('landing')
    else : 
        form = UserCreationForm()
    context = {
        'form' : form,
    }
    return render(request, 'signup.html', context)