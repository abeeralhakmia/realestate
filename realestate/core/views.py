from django.shortcuts import render
from django.views.generic import TemplateView,DetailView,UpdateView,DeleteView,ListView,CreateView
from django.contrib.auth.mixins import LoginRequiredMixin
from .forms import ContactUsForm     #1
from django.urls import reverse_lazy  #2

# Create your views here.
class IndexView(TemplateView):
    template_name='index.html'

class ContactUsView(CreateView):
    template_name='contact.html'
    form_class= ContactUsForm
    success_url=reverse_lazy('core:contact')

class AboutView(TemplateView):
    template_name='about.html'

class GalleryView(TemplateView):
    template_name='gallery.html'

class IndexMapView(TemplateView):
    template_name='index_map.html'

class IndexParallaxView(TemplateView):
    template_name='index_parallax.html'

class IndexSlideShowView(TemplateView):
    template_name='index_slideshow.html'

class IndexVideoView(TemplateView):
    template_name='index_video.html'

class PropertyView(TemplateView):
    template_name='property.html'


class PropertyDetailsView(DetailView):
    template_name='property_details.html'


class AgentProfileDetailView(DetailView):
    template_name='agent_profile.html'

# class LoginView(LoginRequiredMixin,CreateView):
#     template_name='login.html'
#     # model=
#     # fields=[]

# class RegisterView(CreateView):
#     template_name='register.html'
#     form_class= CustomUserForm
#     # success_url=reverse_lazy('core:login')
#     success_url="/"

class FaqView(TemplateView):
    template_name='faq.html'

class E404View(TemplateView):
    template_name='404.html'

class BlogView(TemplateView):
    template_name='blog.html'

class Blog_BostView(TemplateView):
    template_name='blog.html'