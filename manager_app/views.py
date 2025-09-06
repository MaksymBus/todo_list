from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.views import generic

from manager_app.forms import TagForm, TaskForm
from manager_app.models import Task, Tag


class TagListView(generic.ListView):
    model = Tag
    context_object_name = "tag_list"
    template_name = "manager_app/tag_list.html"
    paginate_by = 5


class TagCreatView(generic.CreateView):
    model = Tag
    form_class = TagForm
    success_url = reverse_lazy("manager_app:tag-list")


class TagUpdateView(generic.UpdateView):
    model = Tag
    form_class = TagForm
    success_url = reverse_lazy("manager_app:tag-list")


class TagDeleteView(generic.DeleteView):
    model = Tag
    success_url = reverse_lazy("manager_app:tag-list")


class TaskListView(generic.ListView):
    model = Task
    context_object_name = "task_list"
    template_name = "manager_app/task_list.html"
    paginate_by = 5


class TaskCreatView(generic.CreateView):
    model = Task
    form_class = TaskForm
    success_url = reverse_lazy("manager_app:task-list")


class TaskUpdateView(generic.UpdateView):
    model = Task
    form_class = TaskForm
    success_url = reverse_lazy("manager_app:task-list")


class TaskDeleteView(generic.DeleteView):
    model = Task
    success_url = reverse_lazy("manager_app:task-list")


class ToggleCompletedTask(generic.View):

    @staticmethod
    def post(request, pk):
        task = Task.objects.get(id=pk)
        if task.completed:
            task.completed = False
        else:
            task.completed = True
        task.save()
        return redirect(
            reverse_lazy("manager_app:task-list")
        )
