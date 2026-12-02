from django.urls import path
from . import views

urlpatterns = [
    path("", views.TaskListView.as_view(), name="home"),
    path("tasks/add/", views.TaskCreateView.as_view(), name="task-add"),
    path("tasks/<int:pk>/edit/", views.TaskUpdateView.as_view(), name="task-edit"),
    path(
        "tasks/<int:pk>/delete/",
        views.TaskDeleteView.as_view(),
        name="task-delete",
    ),
    path("tasks/<int:pk>/toggle/", views.task_toggle, name="task-toggle"),
    path("tags/", views.TagListView.as_view(), name="tag-list"),
    path("tags/add/", views.TagCreateView.as_view(), name="tag-add"),
    path("tags/<int:pk>/edit/", views.TagUpdateView.as_view(), name="tag-edit"),
    path(
        "tags/<int:pk>/delete/",
        views.TagDeleteView.as_view(),
        name="tag-delete",
    ),
]
