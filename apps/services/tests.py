from django.test import TestCase

from .models import Service


class ServiceTests(TestCase):
    def test_feature_list(self):
        service = Service(title="T", description="d", features="a\n\nb\n")
        self.assertEqual(service.feature_list, ["a", "b"])
