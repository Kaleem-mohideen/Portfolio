from django.db import models

from apps.core.models import OrderedModel, TimeStampedModel
from apps.core.utils import split_lines


class Service(OrderedModel, TimeStampedModel):
    """Something the owner offers, e.g. 'Backend development'."""

    title = models.CharField(max_length=80)
    description = models.TextField()
    icon = models.CharField(
        max_length=8, default="⚙", help_text="A single emoji or symbol."
    )
    features = models.TextField(blank=True, help_text="One bullet per line.")
    is_active = models.BooleanField(default=True)

    class Meta(OrderedModel.Meta):
        verbose_name = "Service"

    def __str__(self):
        return self.title

    @property
    def feature_list(self):
        return split_lines(self.features)
