from django.urls import path
from .views import RegisterView,UserLoginView,UserLogoutView,VendorApplyView

app_name="users"

urlpatterns=[
    path('register/' , RegisterView.as_view(),name='register') ,
    path('login/' , UserLoginView.as_view(),name='login') ,
    path('logout/' , UserLogoutView.as_view(),name='logout') ,
    path("apply_vendor",VendorApplyView.as_view(),name='apply_vendor'),
]