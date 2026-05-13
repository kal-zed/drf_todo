from django.urls import path
from . import views

urlpatterns= [
    path("todos/",views.TodoListCreatView.as_view(),name="todos_list")
]
