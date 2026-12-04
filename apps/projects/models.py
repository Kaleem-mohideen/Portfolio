"""Portfolio projects with galleries and highlight bullets."""
from django.db import models
from django.urls import reverse

from apps.core.models import OrderedModel, TimeStampedModel
from apps.core.utils import split_lines, unique_slugify


class Project(OrderedModel, TimeStampedModel):
    """A showcased piece of work."""

    CATEGORY_CHOICES = [
        ("web", "Web applications"),
        ("automation", "Automation"),
        ("data", "Data & dashboards"),
        ("ai_ml", "AI & machine learning"),
        ("scraping", "Web scraping"),
        ("other", "Other"),
    ]
    STATUS_CHOICES = [
        ("live", "Live"),
        ("delivered", "Delivered to client"),
        ("archived", "Archived"),
        ("learning", "Learning project"),
    ]

    title = models.CharField(max_length=140)
    slug = models.SlugField(max_length=160, unique=True, blank=True)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default="web")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="delivered")
    summary = models.CharField(max_length=240)
    description = models.TextField(help_text="Separate paragraphs with a blank line.")
    cover_image = models.ImageField(upload_to="projects/covers/", blank=True)
    icon = models.CharField(max_length=8, default="▣", help_text="Shown when no cover image exists.")
    technologies = models.ManyToManyField(
        "skills.Technology", blank=True, related_name="projects"
    )
    live_url = models.CharField(max_length=300, blank=True, default="/dummy/live-demo/")
    source_url = models.CharField(max_length=300, blank=True, default="/dummy/source-code/")
    completed_on = models.DateField(null=True, blank=True)
    is_featured = models.BooleanField(default=False)
    is_published = models.BooleanField(default=True)

    class Meta(OrderedModel.Meta):
        verbose_name = "Project"

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = unique_slugify(self, self.title)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse("projects:detail", kwargs={"slug": self.slug})

    @property
    def description_paragraphs(self):
        blocks = [block.strip() for block in self.description.split("\n\n")]
        return [block for block in blocks if block]


class ProjectHighlight(OrderedModel):
    """A short bullet describing a notable result or feature."""

    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name="highlights")
    text = models.CharField(max_length=240)

    class Meta(OrderedModel.Meta):
        pass

    def __str__(self):
        return self.text[:60]


class ProjectImage(OrderedModel):
    """Extra screenshots shown on the project detail page."""

    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name="images")
    image = models.ImageField(upload_to="projects/gallery/")
    caption = models.CharField(max_length=140, blank=True)

    class Meta(OrderedModel.Meta):
        pass

    def __str__(self):
        return self.caption or f"Image {self.pk}"
