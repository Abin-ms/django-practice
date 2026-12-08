from django.urls import path
from . import views

urlpatterns = [
    path('accounthome',views.accounthome_view,name='account_home'),
    path('login/',views.login,name='loginpage'),
    path('registerview',views.register,name='register')
]