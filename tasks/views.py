from django.shortcuts import render, redirect, get_object_or_404
from .forms import TaskForm
from projects.models import Project
from .models import Task

def create_task(request, project_id):

    project = get_object_or_404(
        Project,
        id=project_id
    )

    if request.method == "POST":

        form = TaskForm(request.POST)

        if form.is_valid():

            task = form.save(commit=False)
            task.project = project
            task.save()

            return redirect(
                "project_detail",
                id=project.id
            )

    else:

        form = TaskForm()


    return render(
        request,
        "create_task.html",
        {
            "form": form,
            "project": project
        }
    )

def task_detail(request, id):

    task = get_object_or_404(
        Task,
        id=id
    )

    comments = task.comments.all()

    return render(
        request,
        "task_detail.html",
        {
            "task": task,
            "comments": comments
        }
    )