"""Skill categories, skills with proficiency, and reusable technology tags."""
from django.core.validators import MaxValueValidator
from django.db import models

from apps.core.models import OrderedModel, TimeStampedModel
from apps.core.utils import unique_slugify


class Technology(TimeStampedModel):
    """A tag attached to projects and jobs (Django, Pandas, ...)."""

    name = models.CharField(max_length=60, unique=True)
    slug = models.SlugField(max_length=70, unique=True, blank=True)

    class Meta:
        ordering = ["name"]
        verbose_name_plural = "Technologies"

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = unique_slugify(self, self.name)
        super().save(*args, **kwargs)


class SkillCategory(OrderedModel, TimeStampedModel):
    """A group of related skills, e.g. 'Backend'."""

    name = models.CharField(max_length=60)
    icon = models.CharField(max_length=8, default="◆")
    description = models.CharField(max_length=160, blank=True)

    class Meta(OrderedModel.Meta):
        verbose_name_plural = "Skill categories"

    def __str__(self):
        return self.name


class Skill(OrderedModel, TimeStampedModel):
    """One skill with a 0-100 proficiency value."""

    category = models.ForeignKey(
        SkillCategory, on_delete=models.CASCADE, related_name="skills"
    )
    name = models.CharField(max_length=60)
    proficiency = models.PositiveSmallIntegerField(
        default=70, validators=[MaxValueValidator(100)]
    )
    years = models.PositiveSmallIntegerField(default=1)
    is_featured = models.BooleanField(
        default=False, help_text="Featured skills appear in the hero ticker."
    )

    class Meta(OrderedModel.Meta):
        unique_together = ("category", "name")

    def __str__(self):
        return f"{self.name} ({self.proficiency}%)"

    @property
    def level_label(self):
        if self.proficiency >= 85:
            return "Expert"
        if self.proficiency >= 70:
            return "Advanced"
        if self.proficiency >= 50:
            return "Intermediate"
        return "Learning"
