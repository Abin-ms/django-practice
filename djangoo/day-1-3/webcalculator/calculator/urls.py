from django.urls import path
from . import views

urlpatterns=[
    path('',views.home,name='homepage'),
    path('addition/<int:num1>/<int:num2>',views.add,name='addition_view'),
    path('subtraction/<int:num1>/<int:num2>',views.sub,name='sub_view'),
    path('multiplication/<int:num1>/<int:num2>',views.multi,name='Product_view'),
    path('division/<int:num1>/<int:num2>',views.divi,name='division_view'),
]
