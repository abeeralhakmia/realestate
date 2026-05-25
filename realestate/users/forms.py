from django import forms        #1
from .models import CustomUser  #2
from django.contrib.auth.forms import UserCreationForm

class RegisterForm(UserCreationForm):
    class Meta:
        model = CustomUser
        fields=['username','email','password','phone','is_owner']


class LoginForm(UserCreationForm):
    class Meta:
        model = CustomUser
        fields=['username','password']