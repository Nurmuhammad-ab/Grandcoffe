from django.urls import path
from blog.views import *
urlpatterns = [
    path('',index,name='index'),
    path('about',about,name='about'),
    path('contact',contact,name='contact'),
    path('gallery',gallery,name='gallery'),
    path('services',services,name='services'),
]