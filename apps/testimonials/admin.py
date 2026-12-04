from django.contrib import admin

from .models import Testimonial


@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ("author_name", "company", "rating", "order", "is_active")
    list_editable = ("order", "is_active")
    search_fields = ("author_name", "company", "quote")
