from django.test import TestCase

from .models import Profile, SocialLink, Stat


class ProfileTests(TestCase):
    def test_defaults_are_placeholders(self):
        profile = Profile.load()
        self.assertEqual(profile.display_name, "Your Name")
        self.assertEqual(profile.email, "xxxx@example.com")

    def test_roles_split_by_line(self):
        profile = Profile.load()
        profile.rotating_roles = "One\n\nTwo\n"
        self.assertEqual(profile.roles, ["One", "Two"])

    def test_about_paragraphs(self):
        profile = Profile.load()
        profile.about = "First.\n\nSecond.\n\n\n"
        self.assertEqual(profile.about_paragraphs, ["First.", "Second."])

    def test_first_name(self):
        self.assertEqual(Profile.load().first_name, "Your")


class SocialLinkTests(TestCase):
    def test_default_url_is_placeholder(self):
        link = SocialLink.objects.create(platform="github", label="GitHub")
        self.assertEqual(link.url, "/dummy/profile/")
        self.assertFalse(link.is_external)
        self.assertEqual(link.glyph, "gh")

    def test_external_detection(self):
        link = SocialLink(platform="other", label="x", url="https://example.com")
        self.assertTrue(link.is_external)


class StatTests(TestCase):
    def test_str(self):
        self.assertEqual(str(Stat(label="Projects", value=4, suffix="+")), "Projects: 4+")
