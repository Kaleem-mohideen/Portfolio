from django.test import TestCase, override_settings
from django.urls import reverse

from .models import ContactMessage

VALID = {"name": "Visitor", "email": "visitor@example.com", "subject": "Hi", "message": "A message long enough."}
AJAX = {"HTTP_X_REQUESTED_WITH": "XMLHttpRequest"}


@override_settings(CONTACT_COOLDOWN_SECONDS=0)
class ContactTests(TestCase):
    url = "/contact/send/"

    def test_valid_submission_saved(self):
        response = self.client.post(self.url, VALID, **AJAX)
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.json()["ok"])
        self.assertEqual(ContactMessage.objects.count(), 1)

    def test_invalid_email_rejected(self):
        response = self.client.post(self.url, {**VALID, "email": "nope"}, **AJAX)
        self.assertEqual(response.status_code, 400)
        self.assertIn("email", response.json()["errors"])

    def test_short_message_rejected(self):
        response = self.client.post(self.url, {**VALID, "message": "short"}, **AJAX)
        self.assertEqual(response.status_code, 400)

    def test_honeypot_blocks_bots(self):
        response = self.client.post(self.url, {**VALID, "website": "spam"}, **AJAX)
        self.assertEqual(response.status_code, 400)
        self.assertEqual(ContactMessage.objects.count(), 0)

    def test_non_ajax_redirects(self):
        response = self.client.post(self.url, VALID)
        self.assertRedirects(response, reverse("core:home") + "#contact", fetch_redirect_response=False)

    def test_get_not_allowed(self):
        self.assertEqual(self.client.get(self.url).status_code, 405)


class ContactCooldownTests(TestCase):
    @override_settings(CONTACT_COOLDOWN_SECONDS=60)
    def test_second_message_rate_limited(self):
        self.client.post("/contact/send/", VALID, **AJAX)
        response = self.client.post("/contact/send/", VALID, **AJAX)
        self.assertEqual(response.status_code, 429)
        self.assertEqual(ContactMessage.objects.count(), 1)
