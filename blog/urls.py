from django.urls import path
from django.views.generic import detail

from .views import *

urlpatterns = [
    path('', index, name='index'),
    path('about/', about, name='about'),
    path('contact/', contact, name='contact'),
    path('product/', product, name='product'),
    path('service/', service, name='service'),
    path('gallery/', gallery, name='gallery'),
    path('detail/<slug:slug>', detail, name='detail'),
]