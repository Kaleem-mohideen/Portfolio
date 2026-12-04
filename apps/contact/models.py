from django.db import models

from apps.core.models import TimeStampedModel


class ContactMessage(TimeStampedModel):
    """A message submitted through the public contact form."""

    name = models.CharField(max_length=80)
    email = models.EmailField()
    subject = models.CharField(max_length=140, blank=True)
    message = models.TextField(max_length=3000)
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name}: {self.subject or 'No subject'}"
