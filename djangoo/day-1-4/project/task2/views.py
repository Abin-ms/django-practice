from django.shortcuts import render

# Create your views here.
def base_view(request):
    return render(request,'task2/index.html')

def home_view(request):
    return render(request,'task2/home.html')

def about_view(request):
    return render(request,'task2/about.html')

def blog_view(request):
    return render(request,'task2/blogs.html')