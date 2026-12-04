"""Load sample portfolio content: ``python manage.py seed_portfolio``."""
from django.core.management.base import BaseCommand
from django.db import transaction

from apps.blog.models import Post
from apps.contact.models import ContactMessage
from apps.core import seed_data as data
from apps.core.models import NavItem, SiteSettings
from apps.education.models import Certificate, Education
from apps.experience.models import Achievement, Experience
from apps.profiles.models import Profile, SocialLink, Stat
from apps.projects.models import Project, ProjectHighlight
from apps.services.models import Service
from apps.skills.models import Skill, SkillCategory, Technology
from apps.testimonials.models import Testimonial

SECTION_MODELS = [
    NavItem, SocialLink, Stat, Service, Achievement, Experience, ProjectHighlight,
    Project, Skill, SkillCategory, Technology, Education, Certificate, Testimonial, Post,
]


class Command(BaseCommand):
    help = "Populate the database with sample (placeholder) portfolio content."

    def add_arguments(self, parser):
        parser.add_argument(
            "--flush",
            action="store_true",
            help="Delete existing section content before loading the sample data.",
        )

    @transaction.atomic
    def handle(self, *args, **options):
        if options["flush"]:
            self._flush()
        self._seed_settings()
        self._seed_profile()
        self._seed_simple_lists()
        technologies = self._seed_technologies()
        self._seed_skills()
        self._seed_experience(technologies)
        self._seed_projects(technologies)
        self.stdout.write(self.style.SUCCESS("Sample portfolio content loaded."))

    # ------------------------------------------------------------------
    def _flush(self):
        for model in SECTION_MODELS:
            model.objects.all().delete()
        ContactMessage.objects.all().delete()
        self.stdout.write("Existing section content removed.")

    def _seed_settings(self):
        settings_obj = SiteSettings.load()
        for field, value in data.SITE_SETTINGS.items():
            setattr(settings_obj, field, value)
        settings_obj.save()

    def _seed_profile(self):
        profile = Profile.load()
        for field, value in data.PROFILE.items():
            setattr(profile, field, value)
        profile.save()

    def _seed_simple_lists(self):
        NavItem.objects.all().delete()
        for order, (label, anchor) in enumerate(data.NAV_ITEMS, start=1):
            NavItem.objects.create(label=label, anchor=anchor, order=order)

        SocialLink.objects.all().delete()
        for order, (platform, label, url) in enumerate(data.SOCIAL_LINKS, start=1):
            SocialLink.objects.create(platform=platform, label=label, url=url, order=order)

        Stat.objects.all().delete()
        for order, (label, value, suffix) in enumerate(data.STATS, start=1):
            Stat.objects.create(label=label, value=value, suffix=suffix, order=order)

        Service.objects.all().delete()
        for order, item in enumerate(data.SERVICES, start=1):
            Service.objects.create(order=order, **item)

        Education.objects.all().delete()
        for order, item in enumerate(data.EDUCATION, start=1):
            Education.objects.create(order=order, **item)

        Certificate.objects.all().delete()
        for order, (title, issuer, issued_on) in enumerate(data.CERTIFICATES, start=1):
            Certificate.objects.create(title=title, issuer=issuer, issued_on=issued_on, order=order)

        Testimonial.objects.all().delete()
        for order, item in enumerate(data.TESTIMONIALS, start=1):
            Testimonial.objects.create(order=order, **item)

        Post.objects.all().delete()
        for item in data.POSTS:
            Post.objects.create(**item)

    def _seed_technologies(self):
        return {name: Technology.objects.get_or_create(name=name)[0] for name in data.TECHNOLOGIES}

    def _seed_skills(self):
        SkillCategory.objects.all().delete()
        for cat_order, item in enumerate(data.SKILL_CATEGORIES, start=1):
            category = SkillCategory.objects.create(
                name=item["name"], icon=item["icon"],
                description=item["description"], order=cat_order,
            )
            for order, (name, level, years, featured) in enumerate(item["skills"], start=1):
                Skill.objects.create(
                    category=category, name=name, proficiency=level,
                    years=years, is_featured=featured, order=order,
                )

    def _seed_experience(self, technologies):
        Experience.objects.all().delete()
        for item in data.EXPERIENCES:
            item = dict(item)
            tech_names = item.pop("technologies")
            achievements = item.pop("achievements")
            experience = Experience.objects.create(**item)
            experience.technologies.set(technologies[n] for n in tech_names if n in technologies)
            for order, text in enumerate(achievements, start=1):
                Achievement.objects.create(experience=experience, text=text, order=order)

    def _seed_projects(self, technologies):
        Project.objects.all().delete()
        for order, item in enumerate(data.PROJECTS, start=1):
            item = dict(item)
            tech_names = item.pop("technologies")
            highlights = item.pop("highlights")
            featured = item.pop("featured")
            project = Project.objects.create(is_featured=featured, order=order, **item)
            project.technologies.set(technologies[n] for n in tech_names if n in technologies)
            for h_order, text in enumerate(highlights, start=1):
                ProjectHighlight.objects.create(project=project, text=text, order=h_order)
