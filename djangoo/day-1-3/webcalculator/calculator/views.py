from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def home(request):
    return HttpResponse("home page niggaa")

def add(request,num1,num2):
    return HttpResponse(f'Sum is {num1+num2}')

def sub(request,num1,num2):
    if(num2>num1):
        return HttpResponse(f'Difference is : {num2-num1}')
    else:
        return HttpResponse(f'Difference is : {num1-num2}')

def multi(request,num1,num2):
    return HttpResponse(f'Product is : {num1*num2}')

def divi(request,num1,num2):
    return HttpResponse(f'Result of division : {num1/num2}')
