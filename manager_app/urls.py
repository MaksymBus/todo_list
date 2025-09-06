from django.urls import path

from manager_app.views import (
    TaskListView,
    TaskCreatView,
    TaskUpdateView,
    TaskDeleteView,
    ToggleCompletedTask,
    TagListView,
    TagCreatView,
    TagUpdateView,
    TagDeleteView
)


urlpatterns = [
    path(
        "",
        TaskListView.as_view(),
        name="task-list"
    ),
    path(
        "task-create/",
        TaskCreatView.as_view(),
        name="task-create"
    ),
    path(
        "task-update/<int:pk>/",
        TaskUpdateView.as_view(),
        name="task-update"
    ),
    path(
        "task-delete/<int:pk>/",
        TaskDeleteView.as_view(),
        name="task-delete"
    ),
    path(
        "toggle_completed/<int:pk>/",
        ToggleCompletedTask.as_view(),
        name="toggle-task-completed"
    ),
    path(
        "tags/",
        TagListView.as_view(),
        name="tag-list"
    ),
    path(
        "tags/tag-create/",
        TagCreatView.as_view(),
        name="tag-create"
    ),
    path(
        "tag-update/<int:pk>/",
        TagUpdateView.as_view(),
        name="tag-update"
    ),
    path(
        "tag-delete/<int:pk>/",
        TagDeleteView.as_view(),
        name="tag-delete"
    ),
]

app_name = "manager_app"
