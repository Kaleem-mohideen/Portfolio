from django.contrib import admin

from apps.core.admin import SingletonAdmin

from .models import Profile, SocialLink, Stat


@admin.register(Profile)
class ProfileAdmin(SingletonAdmin):
    fieldsets = (
        ("Identity", {"fields": ("display_name", "headline", "rotating_roles", "avatar")}),
        ("Story", {"fields": ("summary", "about")}),
        ("Contact details", {"fields": ("location", "email", "phone", "resume_link")}),
        ("Availability", {"fields": ("availability", "availability_note")}),
    )


@admin.register(SocialLink)
class SocialLinkAdmin(admin.ModelAdmin):
    list_display = ("label", "platform", "url", "order", "is_active")
    list_editable = ("order", "is_active")
    list_filter = ("platform", "is_active")


@admin.register(Stat)
class StatAdmin(admin.ModelAdmin):
    list_display = ("label", "value", "suffix", "order")
    list_editable = ("value", "suffix", "order")
