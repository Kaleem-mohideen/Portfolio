from django.test import TestCase
from django.urls import reverse

from .models import Project
from .selectors import get_project_categories


class ProjectModelTests(TestCase):
    def test_slug_generated_and_unique(self):
        a = Project.objects.create(title="My Project", summary="s", description="d")
        b = Project.objects.create(title="My Project", summary="s", description="d")
        self.assertEqual(a.slug, "my-project")
        self.assertEqual(b.slug, "my-project-2")

    def test_description_paragraphs(self):
        project = Project(description="One.\n\nTwo.")
        self.assertEqual(project.description_paragraphs, ["One.", "Two."])


class ProjectViewTests(TestCase):
    def setUp(self):
        self.web = Project.objects.create(title="Web One", summary="s", description="d", category="web")
        self.data = Project.objects.create(title="Data One", summary="s", description="d", category="data")
        Project.objects.create(title="Draft", summary="s", description="d", is_published=False)

    def test_list_excludes_unpublished(self):
        response = self.client.get(reverse("projects:list"))
        self.assertContains(response, "Web One")
        self.assertNotContains(response, "Draft")

    def test_category_filter(self):
        response = self.client.get(reverse("projects:list"), {"category": "data"})
        self.assertContains(response, "Data One")
        self.assertNotContains(response, "Web One")

    def test_detail_page(self):
        response = self.client.get(self.web.get_absolute_url())
        self.assertEqual(response.status_code, 200)

    def test_unpublished_detail_404(self):
        draft = Project.objects.get(title="Draft")
        self.assertEqual(self.client.get(draft.get_absolute_url()).status_code, 404)

    def test_categories_only_used_ones(self):
        values = [value for value, _ in get_project_categories()]
        self.assertEqual(sorted(values), ["data", "web"])
