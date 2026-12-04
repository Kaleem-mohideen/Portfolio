from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models

from apps.core.models import OrderedModel, TimeStampedModel


class Testimonial(OrderedModel, TimeStampedModel):
    """A short quote from a client or colleague (sample text by default)."""

    author_name = models.CharField(max_length=80, default="Sample Client")
    author_role = models.CharField(max_length=100, blank=True)
    company = models.CharField(max_length=100, blank=True)
    quote = models.TextField()
    rating = models.PositiveSmallIntegerField(
        default=5, validators=[MinValueValidator(1), MaxValueValidator(5)]
    )
    is_active = models.BooleanField(default=True)

    class Meta(OrderedModel.Meta):
        pass

    def __str__(self):
        return f"{self.author_name} ({self.rating}/5)"
