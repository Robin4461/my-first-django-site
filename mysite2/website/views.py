from django.shortcuts import render, redirect
from django.http import HttpResponse , JsonResponse, HttpResponseRedirect
from website.models import *
from website.forms import *
from django.contrib import messages

# Create your views here.


def home_view(request):
    return render(request, 'website/index.html')




def about_view(request):
    return render(request, 'website/about.html')




def contact_view(request):
    if request.method == 'POST':
        thisform = ContactForm(request.POST)
        if thisform.is_valid():
            thisform.save()
            messages.add_message(request, messages.SUCCESS, 'good')
        else:
            messages.add_message(request, messages.ERROR, 'nothing')
    
    thisform = ContactForm()
    context = {'form': thisform}
    return render(request, 'website/contact.html', context=context)




def newsletter_view(request):
    if request.method == 'POST':
        thisform = NewsLetterForm(request.POST)
        if thisform.is_valid():
            thisform.save()
            messages.add_message(request, messages.SUCCESS, 'ok')
        else:
            messages.add_message(request, messages.ERROR, 'nooooo')
    
    thisform = NewsLetterForm()
    context = {'form': thisform}
    return render(request, 'base.html', context=context)





def test(request):
    return HttpResponse(' this is new test for new project')