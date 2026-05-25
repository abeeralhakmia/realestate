# from .views import IndexView ,ContactUsView , AboutView , GalleryView , IndexMapView,IndexParallaxView,IndexSlideShowView,IndexVideoView,PropertyDetailsView,PropertyView,AgentProfileDetailView,FaqView,E404View
from django.urls import path
from .views import *

app_name="core"

urlpatterns=[
    path('index/' , IndexView.as_view(),name='index') ,
    path('contact/' , ContactUsView.as_view(),name='contact') ,
    path('about/', AboutView.as_view(), name='about'),
    path('gallery/', GalleryView.as_view(), name='gallery'),
    path('index_map/', IndexMapView.as_view(), name='index_map'),
    path('index_parallax/', IndexParallaxView.as_view(), name='index_parallax'),
    path('index_slideshow/', IndexSlideShowView.as_view(), name='index_slideshow'),
    path('index_video/', IndexVideoView.as_view(), name='index_video'),
    path('property/', PropertyView.as_view(), name='property'),
    path('property_details/', PropertyDetailsView.as_view(), name='property_details'),
    path('agent_profile/', AgentProfileDetailView.as_view(), name='agent_profile'),
    # path('login/', LoginView.as_view(), name='login'),
    # path('register/', RegisterView.as_view(), name='register'),
    path('faq/', FaqView.as_view(), name='faq'),
    path('404/', E404View.as_view(), name='404'),
    path('blog/', BlogView.as_view(), name='blog'),
    path('blog_post/', Blog_BostView.as_view(), name='blog_post'),
]