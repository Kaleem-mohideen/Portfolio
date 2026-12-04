from django.contrib import admin

from .models import Project, ProjectHighlight, ProjectImage


class HighlightInline(admin.TabularInline):
    model = ProjectHighlight
    extra = 1
    fields = ("text", "order")


class ImageInline(admin.TabularInline):
    model = ProjectImage
    extra = 0
    fields = ("image", "caption", "order")


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "status", "is_featured", "is_published", "order")
    list_editable = ("is_featured", "is_published", "order")
    list_filter = ("category", "status", "is_featured", "is_published")
    search_fields = ("title", "summary", "description")
    prepopulated_fields = {"slug": ("title",)}
    filter_horizontal = ("technologies",)
    inlines = [HighlightInline, ImageInline]
    fieldsets = (
        ("Basics", {"fields": ("title", "slug", "category", "status", "summary")}),
        ("Story", {"fields": ("description", "technologies")}),
        ("Media", {"fields": ("cover_image", "icon")}),
        ("Links", {"fields": ("live_url", "source_url")}),
        ("Publishing", {"fields": ("completed_on", "is_featured", "is_published", "order")}),
    )
