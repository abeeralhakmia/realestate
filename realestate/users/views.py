from django.shortcuts import render
from django.views.generic import TemplateView,DetailView,UpdateView,DeleteView,ListView,CreateView
from django.contrib.auth.mixins import LoginRequiredMixin
# from .forms import RegisterForm,LoginForm     #1
from .forms import UserRegisterForm,VendorApllicationForm
from django.urls import reverse_lazy  #2
from .models import User,VendorApplication #3
from django.contrib.auth.views import LoginView, LogoutView  #4
from django import forms    #5
from django.contrib import messages
# Create your views here.


class RegisterView(CreateView):
    
    template_name='user/register.html'
    form_class= UserRegisterForm
    success_url=reverse_lazy("user:login")
    # success_url="/"
    # def form_invalid(self, form):
    #     print("اخطاء الفورم هي :")
    #     print(form.errors)
    #     return super().form_invalid(form)


class UserLoginView(LoginView):
    template_name='user/login.html'
    def get_form(self, form_class = None):
        form = super().get_form(form_class)
            # الآن نغير الحقل الأول ليصبح خاصاً بالإيميل
        form.fields['username'].label='Email'    # جانغو لا يزال يسمي الحقل داخلياً username ولكن قيمته ستكون الإيميل
        form.fields['username'].widget=forms.EmailInput(attrs={'class':'form-control requiredField input-label' , 'placeholder':'Enter Your Email'})
        form.fields['password'].widget.attrs.update({'class':'form-control requiredField input-label' , 'placeholder':'Enter Your Password'})
        return form
class UserLogoutView(CreateView):
    template_name='logout.html'



class VendorApplyView(LoginRequiredMixin,CreateView):
    template_name='user/apply_vendor.html'
    form_class='VendorApplicationForm'
    login_url=reverse_lazy('user:login')
    def form_valid(self, form):
        #التحقق من عدم وجود طلب معلق
        if VendorApplication.objects.filter(user=self.request.user , status='penging').exists():
            messages.warning(self.request,"You already have a pending application under review. ")
            return self.render_to_response(self.get_context_data(form=form))
        

        if self.request.user.is_vendor:
            messages.info(self.request,"You already registered as professional vendor.")
            return self.render_to_response(self.get_context_data(form=form))
        
        form.instance.user = self.request.user 
        messages.success(self.request , "you profissional vendor application has been submitted successfuly for admin review !")

        return super().form_valid(form)   