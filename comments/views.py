from django.shortcuts import render, redirect, get_object_or_404
from .forms import CommentForm
from tasks.models import Task


def add_comment(request, task_id):

    task = get_object_or_404(
        Task,
        id=task_id
    )

    if request.method == "POST":

        form = CommentForm(request.POST)

        if form.is_valid():

            comment = form.save(commit=False)

            comment.task = task
            comment.user = request.user

            comment.save()

            return redirect(
                "task_detail",
                id=task.id
            )

    else:

        form = CommentForm()


    return render(
        request,
        "add_comment.html",
        {
            "form": form,
            "task": task
        }
    )