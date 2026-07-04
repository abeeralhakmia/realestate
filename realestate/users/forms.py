from django import forms        #1
from .models import User , VendorApplication  #2
from django.contrib.auth.forms import UserCreationForm

class UserRegisterForm(UserCreationForm):
        first_name = forms.CharField(widget=forms.TextInput(attrs={'placeholder': 'First Name', 'class': 'form-control'}))
        last_name = forms.CharField(widget=forms.TextInput(attrs={'placeholder': 'Last Name', 'class': 'form-control'}))
        email = forms.EmailField(widget=forms.EmailInput(attrs={'placeholder': 'Enter Email', 'class': 'form-control'}))
        class Meta(UserCreationForm.Meta):
           model = User
             #ترتيب الحقول كما تظهر في الصفحة
        fields=['first_name','last_name','email','username']
        def __init__(self,*args, **kwargs):
            super().__init__(*args,**kwargs)
            # تخصيص حقول اليوزر نيم والباسورد لتطابق التصميم
            self.fields['username'].widget.attrs.update({'placeholder':'Username' , 'class':'form-control'})
            self.fields['password1'].widget.attrs.update({'placeholder':'password' , 'class':'form-control'})
            self.fields['password2'].widget.attrs.update({'placeholder':'confirm password', 'class':'form-control'})
            self.fields['first_name'].widget.attrs.update({'placeholder':'first name' , 'class':'form-control'})
            self.fields['last_name'].widget.attrs.update({'placeholder':'last name' , 'class':'form-control'})
            self.fields['email'].widget.attrs.update({'placeholder':'Email' , 'class':'form-control'})



class VendorApllicationForm(forms.ModelForm):
     class Meta:
          fields=['agency_name','commercial_registration','phone_number','business_address','website_url','years_of_experience','about_agency','supporting_document']
          widgets= {
               'agency_name':forms.TextInput(attrs={'class':'form-control','placeholder':'e.g. Real Estate Office'}),
               'commercial_registration':forms.TextInput(attrs={'class':'form-control','placeholder':'CR-XXXXXX (Optional)'}),
               'phone-number':forms.TextInput(attrs={'class':'form-control','placeholder':'e.g. +963 9xx xxx xxx'}),
               'business_address':forms.TextInput(attrs={'class':'form-control','placeholder':'City,Street,Building'}),
                'website_url':forms.URLInput(attrs={'class':'form-control','placeholder':'https://example.com (Optional)'}),
                'years_of_experience':forms.NumberInput(attrs={'class':'form-control','min': 0 }),
                'about_agency':forms.Textarea(attrs={'class':'form-control','placeholder':'Describe your primary real estate focous(commercial,residental,university student housing...)','rows':5}),
                'supporting_document':forms.FileInput(attrs={'class':'form-control'}),
                }



              