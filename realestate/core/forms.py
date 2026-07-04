from django import forms        #1
from .models import ContactUs  #2

class ContactUsForm(forms.ModelForm):
    class Meta:
        model = ContactUs
        fields=['name','email','subject','message']
        widgets={
            'name': forms.TextInput(attrs={'placeholder':'Your Name' , 'class':'form-control'}),
            'email':forms.EmailInput(attrs={'placeholder':'Your Email','class':'form-control'}),
            'subject':forms.TextInput(attrs={'placeholder':'Subject' , 'class':'form-control'}),
            'message':forms.Textarea(attrs={'placeholder':'Your Message' , 'class':'form-control' , 'rows':5}),
        }

# class IndexPageForm(forms.ModelForm):
#     class Meta :
#         model = IndexPage
#         fields=['email']