"""Shared abstract models plus the site wide settings and navigation models."""
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models


class TimeStampedModel(models.Model):
    """Adds created/updated timestamps to any model."""

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class OrderedModel(models.Model):
    """Adds a manual ``order`` field so items can be arranged from the admin."""

    order = models.PositiveIntegerField(
        default=0,
        db_index=True,
        help_text="Lower numbers appear first.",
    )

    class Meta:
        abstract = True
        ordering = ["order", "id"]


class SingletonModel(TimeStampedModel):
    """
    A model that only ever has one row (primary key 1).

    Use ``Model.load()`` to fetch it; the row is created on first access.
    """

    class Meta:
        abstract = True

    def save(self, *args, **kwargs):
        self.pk = 1
        # A fresh instance saved over the existing row keeps the original timestamp.
        created = type(self).objects.filter(pk=1).values_list("created_at", flat=True).first()
        if created:
            self.created_at = created
        super().save(*args, **kwargs)

    def delete(self, *args, **kwargs):
        """Singletons cannot be deleted; this is intentionally a no-op."""
        return None

    @classmethod
    def load(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj


class SiteSettings(SingletonModel):
    """Global switches and look-and-feel options editable from the admin."""

    THEME_DARK = "dark"
    THEME_LIGHT = "light"
    THEME_CHOICES = [(THEME_DARK, "Dark"), (THEME_LIGHT, "Light")]

    site_title = models.CharField(max_length=120, default="Your Name | Portfolio")
    tagline = models.CharField(
        max_length=200, default="Python developer building dependable software."
    )
    meta_description = models.CharField(
        max_length=300,
        default="Sample portfolio showcasing backend, automation and data projects.",
    )
    footer_text = models.CharField(
        max_length=200, default="Built with Django. All content shown is sample data."
    )
    default_theme = models.CharField(
        max_length=10, choices=THEME_CHOICES, default=THEME_DARK
    )
    accent_hue = models.PositiveSmallIntegerField(
        default=200,
        validators=[MinValueValidator(0), MaxValueValidator(360)],
        help_text="Accent colour hue from 0 to 360 (200 = blue, 150 = green, 20 = orange).",
    )
    show_placeholder_notice = models.BooleanField(
        default=True,
        help_text="Show a banner explaining that the data on the page is sample content.",
    )
    show_services = models.BooleanField(default=True)
    show_testimonials = models.BooleanField(default=True)
    show_blog = models.BooleanField(default=True)
    enable_pipeline_hero = models.BooleanField(
        default=True, help_text="Animated data-pipeline graphic in the hero section."
    )
    enable_cursor_glow = models.BooleanField(default=True)

    class Meta:
        verbose_name = "Site settings"
        verbose_name_plural = "Site settings"

    def __str__(self):
        return "Site settings"


class NavItem(OrderedModel, TimeStampedModel):
    """An entry in the top navigation bar."""

    label = models.CharField(max_length=40)
    anchor = models.CharField(
        max_length=60,
        help_text="Section id on the home page, for example #projects.",
    )
    is_active = models.BooleanField(default=True)

    class Meta(OrderedModel.Meta):
        verbose_name = "Navigation item"

    def __str__(self):
        return f"{self.label} ({self.anchor})"
