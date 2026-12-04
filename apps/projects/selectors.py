from .models import Project


def get_projects(limit=None):
    queryset = Project.objects.filter(is_published=True).prefetch_related("technologies")
    return queryset[:limit] if limit else queryset


def get_project_categories():
    """Return (value, label) pairs for categories that actually have projects."""
    used = set(
        Project.objects.filter(is_published=True).values_list("category", flat=True)
    )
    return [(value, label) for value, label in Project.CATEGORY_CHOICES if value in used]


def get_related_projects(project, limit=3):
    return (
        Project.objects.filter(is_published=True, category=project.category)
        .exclude(pk=project.pk)[:limit]
    )
