from django.urls import path
from . import views

urlpatterns = [
    path('',views.home,name='home_page'),
    path('demomodelform',views.demo_model_form_view,name='demo_form'),
    path('submissionpage',views.submission_succesfull_view,name='sub_succes'),
]