from django.urls import path
from . import views

urlpatterns = [
    path('',views.temp1_view,name='tempview1'),
    path('profile',views.profile_view,name='profileview'),
    path('condition',views.condition_view,name='condview'),
    path('loopex',views.loop_ex_view,name='loopview'),
]