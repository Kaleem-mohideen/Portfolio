from datetime import timedelta

from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from .models import Post


class PostTests(TestCase):
    def test_reading_time_minimum_one_minute(self):
        self.assertEqual(Post(body="short").reading_time, 1)

    def test_reading_time_scales(self):
        self.assertEqual(Post(body="word " * 450).reading_time, 3)

    def test_tag_list(self):
        self.assertEqual(Post(tags="a, b ,c").tag_list, ["a", "b", "c"])

    def test_future_posts_hidden(self):
        Post.objects.create(title="Later", excerpt="e", body="b", published_at=timezone.now() + timedelta(days=2))
        Post.objects.create(title="Now", excerpt="e", body="b")
        self.assertEqual([p.title for p in Post.objects.published()], ["Now"])

    def test_views(self):
        post = Post.objects.create(title="Hello", excerpt="e", body="One.\n\nTwo.")
        self.assertEqual(self.client.get(reverse("blog:list")).status_code, 200)
        response = self.client.get(post.get_absolute_url())
        self.assertContains(response, "Two.")
