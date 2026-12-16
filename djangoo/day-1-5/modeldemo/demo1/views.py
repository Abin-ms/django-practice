from django.shortcuts import render
from django.http import HttpResponse
from .forms import demoform
# Create your views here.
def home(request):
    return HttpResponse("home page nibbaaa")

def contact_view(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        age = request.POST.get('age')
        email = request.POST.get('email')
        message = request.POST.get('msg')

        print(name)
        print(age)
        print(email)
        print(message)

        return HttpResponse("Request submitted succesfully")
    else:
        return render(request,'demo1/contact.html')

def demo_form_view(request):
    if request.method == 'POST':

        form = demoform(request.POST)

        if form.is_valid():
            name = form.cleaned_data['name']
            email = form.cleaned_data['email']
            message = form.cleaned_data['message']
            

            print(name)

            return HttpResponse("Form submitted succesfully")

    else:
        form = demoform()

    return render(request,'demo1/contact.html',{'form':form})
