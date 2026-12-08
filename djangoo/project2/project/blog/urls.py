from django.urls import path
from . import views

urlpatterns = [
    path('',views.home,name='homepage'),
    path('demo_view',views.demoview,name='demoview'),
    path('html_view',views.html_loading_example,name='htmlview'),
]