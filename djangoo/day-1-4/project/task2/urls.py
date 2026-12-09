from django.urls import path
from . import views

urlpatterns = [
    path('basepage',views.base_view,name='defpg'),
    path('homepage',views.home_view,name='hompg'),
    path('aboutpage',views.about_view,name='abopg'),
    path('blogpage',views.blog_view,name='blogpg'),
]