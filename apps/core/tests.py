from django.core.management import call_command
from django.test import TestCase
from django.urls import reverse

from apps.core.models import NavItem, SiteSettings
from apps.core.utils import split_commas, split_lines, unique_slugify
from apps.skills.models import Technology


class SingletonTests(TestCase):
    def test_site_settings_is_single_row(self):
        first = SiteSettings.load()
        second = SiteSettings.load()
        self.assertEqual(first.pk, second.pk)
        SiteSettings().save()
        self.assertEqual(SiteSettings.objects.count(), 1)

    def test_delete_is_noop(self):
        obj = SiteSettings.load()
        obj.delete()
        self.assertTrue(SiteSettings.objects.exists())


class UtilsTests(TestCase):
    def test_split_helpers(self):
        self.assertEqual(split_lines("a\n\n b \n"), ["a", "b"])
        self.assertEqual(split_commas("x, y,,z"), ["x", "y", "z"])

    def test_unique_slugify_appends_counter(self):
        Technology.objects.create(name="Django")
        candidate = Technology(name="Other")
        self.assertEqual(unique_slugify(candidate, "Django"), "django-2")


class HomePageTests(TestCase):
    def test_home_renders_without_data(self):
        response = self.client.get(reverse("core:home"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Your Name")

    def test_home_renders_with_sample_data(self):
        call_command("seed_portfolio", verbosity=0)
        response = self.client.get(reverse("core:home"))
        self.assertEqual(response.status_code, 200)
        for section_id in ("about", "services", "experience", "projects", "skills", "education", "contact"):
            self.assertContains(response, f'id="{section_id}"')

    def test_hidden_sections_are_not_rendered(self):
        call_command("seed_portfolio", verbosity=0)
        settings_obj = SiteSettings.load()
        settings_obj.show_services = False
        settings_obj.save()
        response = self.client.get(reverse("core:home"))
        self.assertNotContains(response, 'id="services"')

    def test_inactive_nav_item_hidden(self):
        NavItem.objects.create(label="Hidden", anchor="#hidden", is_active=False)
        response = self.client.get(reverse("core:home"))
        self.assertNotContains(response, "#hidden")

    def test_accent_hue_applied(self):
        settings_obj = SiteSettings.load()
        settings_obj.accent_hue = 150
        settings_obj.save()
        response = self.client.get(reverse("core:home"))
        self.assertContains(response, "--accent-hue: 150;")


class PlaceholderPageTests(TestCase):
    def test_dummy_page(self):
        response = self.client.get(reverse("core:dummy", kwargs={"slug": "linkedin"}))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Linkedin")

    def test_404_page(self):
        response = self.client.get("/missing-page/")
        self.assertEqual(response.status_code, 404)

    def test_sitemap(self):
        response = self.client.get("/sitemap.xml")
        self.assertEqual(response.status_code, 200)


class SeedCommandTests(TestCase):
    def test_seed_is_repeatable(self):
        call_command("seed_portfolio", verbosity=0)
        call_command("seed_portfolio", verbosity=0)
        call_command("seed_portfolio", "--flush", verbosity=0)
        from apps.projects.models import Project
        self.assertGreaterEqual(Project.objects.count(), 10)

    def test_seed_contains_no_real_contact_details(self):
        call_command("seed_portfolio", verbosity=0)
        from apps.profiles.models import Profile
        profile = Profile.load()
        self.assertEqual(profile.email, "xxxx@example.com")
        self.assertIn("XXXXX", profile.phone)
