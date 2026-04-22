from django import forms 
from website.models import *




class ContactForm(forms.ModelForm):
    class Meta:
       model = Contact
       fields = ('email', 'message')




class NewsLetterForm(forms.ModelForm):
    
    class Meta:
        model = NewsLetter
        fields = '__all__'