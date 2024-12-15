from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.template import loader
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.forms import UserCreationForm
from django.views.decorators.http import require_POST
from django.contrib.auth import login as auth_login
from django.contrib.auth import logout as auth_logout


# Create your views here.
def login(request):
    if request.method=='POST' :
        form = AuthenticationForm(request, data = request.POST) 
        if form.is_valid() :
            auth_login(request, form.get_user())
            return redirect('landing') 
        else:
            return render(request, 'login.html', {'form': form, 'error': 'Invalid credentials'})
    else :
        form = AuthenticationForm()
    return render(request, 'login.html', context)

def logout(request) :
    auth_logout(request)
    messages.success(request, "You have been logged out successfully.")
    return redirect('landing')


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