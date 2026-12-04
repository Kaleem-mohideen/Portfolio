"""Work history with per-role achievements."""
from django.db import models
from django.utils import timezone

from apps.core.models import OrderedModel, TimeStampedModel


class Experience(TimeStampedModel):
    """One role at one organisation."""

    TYPE_CHOICES = [
        ("full_time", "Full-time"),
        ("contract", "Contract"),
        ("freelance", "Freelance"),
        ("internship", "Internship"),
    ]

    company = models.CharField(max_length=120)
    role = models.CharField(max_length=120)
    employment_type = models.CharField(
        max_length=20, choices=TYPE_CHOICES, default="full_time"
    )
    location = models.CharField(max_length=80, blank=True, default="Remote")
    client = models.CharField(
        max_length=120, blank=True, help_text="Optional end client for the role."
    )
    start_date = models.DateField()
    end_date = models.DateField(
        null=True, blank=True, help_text="Leave empty for a current role."
    )
    summary = models.TextField(blank=True)
    technologies = models.ManyToManyField(
        "skills.Technology", blank=True, related_name="experiences"
    )
    is_visible = models.BooleanField(default=True)

    class Meta:
        ordering = ["-start_date", "-id"]

    def __str__(self):
        return f"{self.role} at {self.company}"

    @property
    def is_current(self):
        return self.end_date is None

    @property
    def period_display(self):
        start = self.start_date.strftime("%b %Y")
        end = "Present" if self.is_current else self.end_date.strftime("%b %Y")
        return f"{start} – {end}"

    @property
    def duration_months(self):
        end = self.end_date or timezone.localdate()
        months = (end.year - self.start_date.year) * 12 + (end.month - self.start_date.month)
        return max(months + 1, 1)

    @property
    def duration_display(self):
        years, months = divmod(self.duration_months, 12)
        parts = []
        if years:
            parts.append(f"{years} yr{'s' if years > 1 else ''}")
        if months:
            parts.append(f"{months} mo{'s' if months > 1 else ''}")
        return " ".join(parts) or "1 mo"


class Achievement(OrderedModel):
    """A bullet point describing impact within an Experience."""

    experience = models.ForeignKey(
        Experience, on_delete=models.CASCADE, related_name="achievements"
    )
    text = models.CharField(max_length=300)

    class Meta(OrderedModel.Meta):
        pass

    def __str__(self):
        return self.text[:60]
