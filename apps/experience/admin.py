from django.contrib import admin

from .models import Achievement, Experience


class AchievementInline(admin.TabularInline):
    model = Achievement
    extra = 1
    fields = ("text", "order")


@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = ("role", "company", "employment_type", "start_date", "end_date", "is_visible")
    list_filter = ("employment_type", "is_visible")
    search_fields = ("role", "company", "client")
    filter_horizontal = ("technologies",)
    inlines = [AchievementInline]
    date_hierarchy = "start_date"
    fieldsets = (
        ("Role", {"fields": ("role", "company", "employment_type", "location", "client")}),
        ("Dates", {"fields": ("start_date", "end_date")}),
        ("Details", {"fields": ("summary", "technologies", "is_visible")}),
    )
