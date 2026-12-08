from django.urls import path
from . import views
urlpatterns = [
    path('',views.homme,name='homepage'),
    path('hello',views.hello_world_view,name='hello_world'),
    path('hellopy',views.hello_python_view,name='hello_python'),
    path('htmlv',views.hello_html_view,name='hello_html'),
    path('add/<int:num1>/<int:num2>',views.helloname,name='hellonm'),
    path('helloquery',views.hello_query,name='helloquerrry'),
    path('special',views.special,name='special'),
    path('postexx',views.post_example,name='postex'),
    path('submitexample',views.submit_example,name='sub_post_ex'),
    path('subj',views.submit_django_form,name='subdjf'),
    path('tempdemo',views.template_demo,name='tempdemoo'),
    path('todos',views.todos_view, name="todos"),
    path('person/<int:person_id>',views.person_details,name='person_details'),
    path('delete_todo/<int:todo_id>',views.delete_todo,name='delete_todo'),
    path('toggle_tododone/<int:todo_id>',views.toggle_todo_done,name='toggle_todo_none'),
] 