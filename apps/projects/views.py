from django.views.generic import DetailView, ListView

from .models import Project
from .selectors import get_project_categories, get_projects, get_related_projects


class ProjectListView(ListView):
    template_name = "projects/project_list.html"
    context_object_name = "projects"

    def get_queryset(self):
        queryset = get_projects()
        category = self.request.GET.get("category")
        if category in dict(Project.CATEGORY_CHOICES):
            queryset = queryset.filter(category=category)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["project_categories"] = get_project_categories()
        context["active_category"] = self.request.GET.get("category", "")
        return context


class ProjectDetailView(DetailView):
    model = Project
    template_name = "projects/project_detail.html"
    context_object_name = "project"

    def get_queryset(self):
        return Project.objects.filter(is_published=True).prefetch_related(
            "technologies", "highlights", "images"
        )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["related_projects"] = get_related_projects(self.object)
        return context
