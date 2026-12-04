from django.db.models import Prefetch

from .models import Skill, SkillCategory


def get_skill_categories():
    """Categories with their skills prefetched, ordered for display."""
    return SkillCategory.objects.prefetch_related(
        Prefetch("skills", queryset=Skill.objects.order_by("order", "id"))
    )


def get_featured_skills():
    return Skill.objects.filter(is_featured=True).select_related("category")
