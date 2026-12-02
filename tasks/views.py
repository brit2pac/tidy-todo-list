from django.http import HttpResponseRedirect
from django.shortcuts import get_object_or_404
from django.urls import reverse_lazy
from django.views.decorators.http import require_POST
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from .forms import TagForm, TaskForm
from .models import Tag, Task


class TaskListView(ListView):
    model = Task
    template_name = "tasks/task_list.html"
    context_object_name = "tasks"
    queryset = Task.objects.prefetch_related("tags")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["open_tasks"] = context["tasks"].filter(is_done=False)
        context["done_tasks"] = context["tasks"].filter(is_done=True)
        return context


class TaskCreateView(CreateView):
    form_class = TaskForm
    template_name = "tasks/task_form.html"
    success_url = reverse_lazy("home")
    extra_context = {"title": "Add task"}


class TaskUpdateView(UpdateView):
    model = Task
    form_class = TaskForm
    template_name = "tasks/task_form.html"
    success_url = reverse_lazy("home")
    extra_context = {"title": "Update task"}


class TaskDeleteView(DeleteView):
    model = Task
    success_url = reverse_lazy("home")


class TagListView(ListView):
    model = Tag
    template_name = "tasks/tag_list.html"
    context_object_name = "tags"


class TagCreateView(CreateView):
    form_class = TagForm
    template_name = "tasks/tag_form.html"
    success_url = reverse_lazy("tag-list")
    extra_context = {"title": "Add tag"}


class TagUpdateView(UpdateView):
    model = Tag
    form_class = TagForm
    template_name = "tasks/tag_form.html"
    success_url = reverse_lazy("tag-list")
    extra_context = {"title": "Update tag"}


class TagDeleteView(DeleteView):
    model = Tag
    success_url = reverse_lazy("tag-list")


@require_POST
def task_toggle(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.is_done = not task.is_done
    task.save(update_fields=["is_done"])
    return HttpResponseRedirect(reverse_lazy("home"))
