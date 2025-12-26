from django.urls import path
from blog.views import *
urlpatterns = [
    path('',index,name='index'),
    path('about',about,name='about'),
    path('contact',contact,name='contact'),
    path('gallery',gallery,name='gallery'),
    path('product',product,name='product'),
    path('service',service,name='service'),
    path('detail/<int:id>', detail, name='detail'),
    path('cream_detail/<int:id>', cream_detail, name='cream_detail'),
    path('about_detail/<int:id>', about_detail, name='about_detail')
]