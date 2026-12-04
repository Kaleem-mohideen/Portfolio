from datetime import date

from django.test import TestCase

from .models import Experience


class ExperienceTests(TestCase):
    def make(self, **kwargs):
        defaults = dict(company="Company A", role="Developer", start_date=date(2021, 1, 1), end_date=date(2022, 3, 31))
        defaults.update(kwargs)
        return Experience.objects.create(**defaults)

    def test_period_display_closed(self):
        self.assertEqual(self.make().period_display, "Jan 2021 – Mar 2022")

    def test_period_display_current(self):
        job = self.make(end_date=None)
        self.assertTrue(job.is_current)
        self.assertTrue(job.period_display.endswith("Present"))

    def test_duration(self):
        self.assertEqual(self.make().duration_display, "1 yr 3 mos")

    def test_short_duration(self):
        job = self.make(start_date=date(2022, 1, 1), end_date=date(2022, 1, 20))
        self.assertEqual(job.duration_display, "1 mo")

    def test_ordering_newest_first(self):
        old = self.make(role="Old", start_date=date(2019, 1, 1), end_date=date(2019, 6, 1))
        new = self.make(role="New", start_date=date(2023, 1, 1), end_date=None)
        self.assertEqual(list(Experience.objects.all()), [new, old])
