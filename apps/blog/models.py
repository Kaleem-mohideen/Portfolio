"""Short technical articles."""
import math

from django.db import models
from django.urls import reverse
from django.utils import timezone

from apps.core.models import TimeStampedModel
from apps.core.utils import split_commas, unique_slugify


class PostQuerySet(models.QuerySet):
    def published(self):
        return self.filter(is_published=True, published_at__lte=timezone.now())


class Post(TimeStampedModel):
    title = models.CharField(max_length=160)
    slug = models.SlugField(max_length=180, unique=True, blank=True)
    excerpt = models.CharField(max_length=260)
    body = models.TextField(help_text="Separate paragraphs with a blank line.")
    tags = models.CharField(max_length=160, blank=True, help_text="Comma separated.")
    cover_image = models.ImageField(upload_to="blog/", blank=True)
    is_published = models.BooleanField(default=True)
    published_at = models.DateTimeField(default=timezone.now)

    objects = PostQuerySet.as_manager()

    class Meta:
        ordering = ["-published_at"]

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = unique_slugify(self, self.title)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse("blog:detail", kwargs={"slug": self.slug})

    @property
    def tag_list(self):
        return split_commas(self.tags)

    @property
    def paragraphs(self):
        blocks = [block.strip() for block in self.body.split("\n\n")]
        return [block for block in blocks if block]

    @property
    def reading_time(self):
        """Estimated minutes to read at 200 words per minute."""
        return max(1, math.ceil(len(self.body.split()) / 200))
