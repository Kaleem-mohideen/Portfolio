from django.test import TestCase

from apps.core.templatetags.portfolio_tags import stars

from .models import Testimonial


class TestimonialTests(TestCase):
    def test_stars_filter(self):
        self.assertEqual(stars(4), "★★★★☆")
        self.assertEqual(stars("bad"), "☆☆☆☆☆")
        self.assertEqual(stars(9), "★★★★★")

    def test_str(self):
        self.assertIn("5/5", str(Testimonial(author_name="A", quote="q")))
