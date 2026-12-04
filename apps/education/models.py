from django.db import models

from apps.core.models import OrderedModel, TimeStampedModel


class Education(OrderedModel, TimeStampedModel):
    """A school, college or degree entry."""

    institution = models.CharField(max_length=140, default="XXXX Institute")
    qualification = models.CharField(max_length=120)
    field_of_study = models.CharField(max_length=120, blank=True)
    start_year = models.PositiveSmallIntegerField()
    end_year = models.PositiveSmallIntegerField(null=True, blank=True)
    grade = models.CharField(max_length=40, blank=True, help_text="e.g. X.X CGPA")
    description = models.TextField(blank=True)

    class Meta(OrderedModel.Meta):
        verbose_name = "Education entry"
        verbose_name_plural = "Education entries"

    def __str__(self):
        return f"{self.qualification} - {self.institution}"

    @property
    def period_display(self):
        return f"{self.start_year} – {self.end_year or 'Present'}"


class Certificate(OrderedModel, TimeStampedModel):
    """A course or certification."""

    title = models.CharField(max_length=140)
    issuer = models.CharField(max_length=120, default="Learning Platform")
    issued_on = models.DateField(null=True, blank=True)
    credential_url = models.CharField(max_length=300, blank=True, default="/dummy/certificate/")

    class Meta(OrderedModel.Meta):
        pass

    def __str__(self):
        return self.title
