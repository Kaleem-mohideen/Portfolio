"""Owner profile, social links and headline statistics."""
from django.db import models

from apps.core.models import OrderedModel, SingletonModel, TimeStampedModel
from apps.core.utils import split_lines


class Profile(SingletonModel):
    """Personal details shown in the hero, about and footer areas."""

    AVAILABILITY_OPEN = "open"
    AVAILABILITY_FREELANCE = "freelance"
    AVAILABILITY_BUSY = "busy"
    AVAILABILITY_CHOICES = [
        (AVAILABILITY_OPEN, "Open to full-time roles"),
        (AVAILABILITY_FREELANCE, "Available for freelance work"),
        (AVAILABILITY_BUSY, "Currently fully booked"),
    ]

    display_name = models.CharField(max_length=80, default="Your Name")
    headline = models.CharField(max_length=120, default="Python Developer")
    rotating_roles = models.TextField(
        default="Django Developer\nAutomation Engineer\nData Dashboard Builder",
        help_text="One role per line. Shown in the typing animation of the hero.",
    )
    summary = models.TextField(
        default="I build dependable Python backends, automation pipelines and dashboards."
    )
    about = models.TextField(
        default="Write a few paragraphs about your background here. "
        "Separate paragraphs with a blank line."
    )
    location = models.CharField(max_length=80, default="City, Country")
    email = models.CharField(max_length=120, default="xxxx@example.com")
    phone = models.CharField(max_length=40, default="+00 XXXXX XXXXX")
    availability = models.CharField(
        max_length=20, choices=AVAILABILITY_CHOICES, default=AVAILABILITY_FREELANCE
    )
    availability_note = models.CharField(
        max_length=160, default="Replies within two working days."
    )
    avatar = models.ImageField(upload_to="profile/", blank=True)
    resume_link = models.CharField(
        max_length=300,
        default="/dummy/resume/",
        help_text="URL of the downloadable resume. Placeholder page by default.",
    )

    class Meta:
        verbose_name = "Profile"
        verbose_name_plural = "Profile"

    def __str__(self):
        return self.display_name

    @property
    def roles(self):
        return split_lines(self.rotating_roles) or [self.headline]

    @property
    def about_paragraphs(self):
        blocks = [block.strip() for block in self.about.split("\n\n")]
        return [block for block in blocks if block]

    @property
    def first_name(self):
        return self.display_name.split()[0] if self.display_name else ""


class SocialLink(OrderedModel, TimeStampedModel):
    """A profile link; defaults point at the placeholder page."""

    PLATFORM_CHOICES = [
        ("linkedin", "LinkedIn"),
        ("github", "GitHub"),
        ("gitlab", "GitLab"),
        ("twitter", "X / Twitter"),
        ("website", "Website"),
        ("email", "Email"),
        ("other", "Other"),
    ]
    GLYPHS = {
        "linkedin": "in",
        "github": "gh",
        "gitlab": "gl",
        "twitter": "x",
        "website": "www",
        "email": "@",
        "other": "↗",
    }

    platform = models.CharField(max_length=20, choices=PLATFORM_CHOICES, default="other")
    label = models.CharField(max_length=60)
    url = models.CharField(max_length=300, default="/dummy/profile/")
    is_active = models.BooleanField(default=True)

    class Meta(OrderedModel.Meta):
        verbose_name = "Social link"

    def __str__(self):
        return f"{self.label} ({self.platform})"

    @property
    def glyph(self):
        return self.GLYPHS.get(self.platform, "↗")

    @property
    def is_external(self):
        return self.url.startswith(("http://", "https://"))


class Stat(OrderedModel, TimeStampedModel):
    """A counter such as 'Projects delivered' shown in the about section."""

    label = models.CharField(max_length=60)
    value = models.PositiveIntegerField(default=0)
    suffix = models.CharField(max_length=6, blank=True, default="+")

    class Meta(OrderedModel.Meta):
        verbose_name = "Statistic"

    def __str__(self):
        return f"{self.label}: {self.value}{self.suffix}"
