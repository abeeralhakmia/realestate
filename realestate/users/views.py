from django.shortcuts import render
from django.views.generic import TemplateView,DetailView,UpdateView,DeleteView,ListView,CreateView
from django.contrib.auth.mixins import LoginRequiredMixin
from .forms import RegisterForm,LoginForm     #1
from django.urls import reverse_lazy  #2
from .models import CustomUser
# Create your views here.


class RegisterView(CreateView):
    model=CustomUser
    template_name='register.html'
    form_class= RegisterForm
    success_url=reverse_lazy('users:login')
    # success_url="/"


class LoginView(LoginRequiredMixin,CreateView):
    template_name='login.html'
    form_class=LoginForm