from django.urls import path
from . import views

urlpatterns = [
    path('',views.temp1_view,name='tempview1'),
]