from django.shortcuts import render, redirect, get_object_or_404
from .forms import ProjectForm
from .models import Project

def create_project(request):

    if request.method == "POST":

        form = ProjectForm(request.POST)

        if form.is_valid():

            project = form.save(commit=False)
            project.created_by = request.user
            project.save()

            form.save_m2m()

            return redirect("/")

    else:

        form = ProjectForm()


    return render(
        request,
        "create_project.html",
        {
            "form": form
        }
    )

def project_detail(request, id):
    project = get_object_or_404(Project, id=id)

    todo_tasks = project.tasks.filter(status="TODO")
    progress_tasks = project.tasks.filter(status="PROGRESS")
    done_tasks = project.tasks.filter(status="DONE")

    return render(
        request,
        "project_detail.html",
        {
            "project": project,
            "todo_tasks": todo_tasks,
            "progress_tasks": progress_tasks,
            "done_tasks": done_tasks,
        },
    )