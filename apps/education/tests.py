from django.test import TestCase

from .models import Education


class EducationTests(TestCase):
    def test_period_display(self):
        self.assertEqual(Education(qualification="Q", start_year=2016, end_year=2020).period_display, "2016 – 2020")
        self.assertEqual(Education(qualification="Q", start_year=2024).period_display, "2024 – Present")
