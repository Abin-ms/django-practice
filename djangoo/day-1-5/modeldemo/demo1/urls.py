from django.urls import path
from . import views

urlpatterns = [
    path('',views.home,name='home_view'),
    path('contact',views.contact_view,name="con_view"),
    path('demoform',views.demo_form_view,name='formmodel'),
]