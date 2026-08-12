from django.urls import path
from .views import create_task
from django.urls import path
from .views import create_task, task_detail

urlpatterns = [
    path(
        "create/<int:project_id>/",
        create_task,
        name="create_task"
    ),
    path(
    "<int:id>/",
    task_detail,
    name="task_detail"
    ),
]