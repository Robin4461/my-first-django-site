from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from blog.views import *



app_name = 'blog'

urlpatterns = [
    path('', blog_home, name='blog-home'),
    path('<int:blogid>', blog_single, name='blog-single'),
    path('category/<str:cat_name>', blog_home, name='category'),
    path('writer/<str:w_username>', blog_home, name='writer'),
    path('search/', blog_search, name='search'),
    # path('contact', contact_view, name='contact'),
    # path('test', test),
]