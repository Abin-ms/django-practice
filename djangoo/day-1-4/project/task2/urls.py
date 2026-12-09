from django.urls import path
from . import views

urlpatterns = [
    path('basepage',views.base_view,name='defpage'),
]