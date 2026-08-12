from django.urls import path
from .views import create_project, project_detail


urlpatterns = [
    path("create/", create_project, name="create_project"),
    path("<int:id>/", project_detail, name="project_detail"),
]