from django.contrib import admin

from .models import NavItem, SiteSettings


class SingletonAdmin(admin.ModelAdmin):
    """Hide the add button once the single row exists and block deletion."""

    def has_add_permission(self, request):
        return not self.model.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(SiteSettings)
class SiteSettingsAdmin(SingletonAdmin):
    fieldsets = (
        ("Search & branding", {"fields": ("site_title", "tagline", "meta_description", "footer_text")}),
        ("Appearance", {"fields": ("default_theme", "accent_hue", "enable_pipeline_hero", "enable_cursor_glow")}),
        ("Visible sections", {"fields": ("show_services", "show_testimonials", "show_blog")}),
        ("Notices", {"fields": ("show_placeholder_notice",)}),
    )


@admin.register(NavItem)
class NavItemAdmin(admin.ModelAdmin):
    list_display = ("label", "anchor", "order", "is_active")
    list_editable = ("order", "is_active")
    list_filter = ("is_active",)
    search_fields = ("label", "anchor")
