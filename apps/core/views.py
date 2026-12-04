"""Home page, placeholder link target and error pages."""
from django.shortcuts import render
from django.views.generic import TemplateView

from apps.blog.selectors import get_latest_posts
from apps.education.selectors import get_certificates, get_education
from apps.experience.selectors import get_experiences
from apps.profiles.selectors import get_stats
from apps.projects.selectors import get_project_categories, get_projects
from apps.services.selectors import get_services
from apps.skills.selectors import get_skill_categories
from apps.testimonials.selectors import get_testimonials


class HomeView(TemplateView):
    """Single page portfolio; each section pulls data from its own app."""

    template_name = "core/home.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update(
            {
                "stats": get_stats(),
                "services": get_services(),
                "experiences": get_experiences(),
                "projects": get_projects(),
                "project_categories": get_project_categories(),
                "skill_categories": get_skill_categories(),
                "education_items": get_education(),
                "certificates": get_certificates(),
                "testimonials": get_testimonials(),
                "latest_posts": get_latest_posts(),
            }
        )
        return context


def dummy_page(request, slug):
    """
    Landing page for every placeholder link in the sample data.

    Replace the links in the admin with real URLs; this view then stops
    being used.
    """
    title = slug.replace("-", " ").replace("_", " ").title()
    return render(request, "core/dummy.html", {"link_name": title})


def page_not_found(request, exception=None):
    return render(request, "404.html", status=404)


def server_error(request):
    return render(request, "500.html", status=500)
