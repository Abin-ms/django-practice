from django.shortcuts import get_object_or_404, redirect, render 
from  django.http import HttpResponse , HttpResponseNotAllowed

from .forms import personform , TodoForm
from .models import Todo , Person
# Create your views here.

def homme(request):
    return HttpResponse("Home pageee")

def hello_world_view(request):
    return HttpResponse("Hello,World")

def hello_python_view(request):
    return HttpResponse("Hello python")

def hello_html_view(request):
    return render(request,'todoos/index.html')

def helloname(request , num1 , num2):
    return HttpResponse(f'hello sum is  {num1 + num2}')

def hello_query(request):
    return HttpResponse(f'Your query was : {request.GET.get("q")}')

def special(request):
    return redirect('hello_html')

def post_example(request):
    if request.method == 'POST':
        form = personform(request.POST)

        if(form.is_valid()):
            name = form.cleaned_data['name']
            age = form.cleaned_data['age']
            job = form.cleaned_data['job']
        # name = request.POST.get('name')
        # age = request.POST.get('age')
        # job = request.POST.get('job') # this is the one way using Html forms and input tags

        return HttpResponse(f'You posted : {name} {age} {job}')

    else:
        return HttpResponseNotAllowed(['POST'])


def submit_example(request):
    return render(request ,'todoos/submit.html')

def submit_django_form  (request):
    form = personform()
    return render(request ,'todoos/submit_djangoform.html',{'form':form})  # rendering into an empty form.

def template_demo(request):
    context = {
        "name" : "abin",
        "age" : 21,
        "skills" : [
            "Python", 
            "java", 
            "Sql", 
            "Javascript"
        ]
    }

    return render(request,'todoos/template_demo.html',context)


def todos_view(request):
    if request.method == 'POST':
        form = TodoForm(request.POST)
        if form.is_valid:
            todo = form.save()
            return HttpResponse('Todo created successfullyy...')
    else:
        form = TodoForm()
        todos = Todo.objects.all()
        return render(request,'todoos/todo.html',{'form':form,'todos':todos})


def person_details(request,person_id):
    person = Person.objects.filter(id=person_id).first()

    return render(request,'todoos/person_details.html',{'person': person})

def delete_todo(request,todo_id):
    todo = Todo.objects.filter(id=todo_id).first()
    todo.delete()

    return HttpResponse('Todod successfully deleted..')

def toggle_todo_done(request, todo_id):
    todo = get_object_or_404(Todo, pk=todo_id)
    todo.done = not todo.done
    todo.save(update_fields=["done"])
    return redirect("todos")