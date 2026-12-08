from django.shortcuts import render,redirect
from django.http import HttpResponse
from accounts import views,urls
# Create your views here.

def home(request):
    return redirect('account_home')

def product_listing(request):
    return HttpResponse("<img src=""> "
    "<h1> product name : HP Victus</h1>  " \
    " <p>Price : 59,999</p>")
def product_offers(request):
    return HttpResponse("<p> Any puchase above 30000 will get a 15% offer</p> ")
