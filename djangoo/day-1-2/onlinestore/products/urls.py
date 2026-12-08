from . import views
from django.urls import path

urlpatterns = [
    path('',views.home,name='homepage'),
    path('product_list',views.product_listing,name='productlist'),
    path('product_offer',views.product_offers,name='productoffers'),
]