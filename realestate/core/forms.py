from django import forms        #1
from .models import ContactUs  #2

class ContactUsForm(forms.ModelForm):
    class Meta:
        model = ContactUs
        fields=['name','email','subject','message']
        