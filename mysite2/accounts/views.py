from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse , JsonResponse, HttpResponseRedirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth.decorators import login_required
from django.urls import reverse
from accounts.models import *
# from accounts.forms import *



def login_view(request):
    if not request.user.is_authenticated:
        if request.method == 'POST':
            thisform = AuthenticationForm(request=request, data=request.POST)
            if thisform.is_valid():
                username = thisform.cleaned_data.get('username')
                password = thisform.cleaned_data.get('password')
                user = authenticate(request, username=username, password=password)
                if user is not None:
                    login(request, user)
                    return redirect('/')
                    
    # else:
    #     return HttpResponse(' wrong')
    thisform = AuthenticationForm()
    context = {'logform': thisform}
    return render(request, 'accounts/login.html', context=context)



@login_required
def logout_view(request):
    # if request.user.is_authenticated:
    logout(request)
    return redirect('/')
    # return render(request, 'accounts/logout.html')



def signup_view(request):
    if not request.user.is_authenticated:
        if request.method == 'POST':
            thisform = UserCreationForm(request.POST)
            if thisform.is_valid():
                thisform.save()
                return redirect('/')

    thisform = UserCreationForm()
    context = {'signform': thisform}
    return render(request, 'accounts/signup.html', context=context)