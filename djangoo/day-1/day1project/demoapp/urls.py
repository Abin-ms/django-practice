from . import views
from django.urls import path

urlpatterns = [
    path('',views.home,name='home'),
    path('about',views.about,name='about_view'),
    path('skills',views.skills,name='skills_view'),
    path('contacts',views.contact,name='contact_view'),
]