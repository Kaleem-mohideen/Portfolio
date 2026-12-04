from django.contrib import admin

from .models import Certificate, Education


@admin.register(Education)
class EducationAdmin(admin.ModelAdmin):
    list_display = ("qualification", "institution", "start_year", "end_year", "grade", "order")
    list_editable = ("order",)
    search_fields = ("qualification", "institution")


@admin.register(Certificate)
class CertificateAdmin(admin.ModelAdmin):
    list_display = ("title", "issuer", "issued_on", "order")
    list_editable = ("order",)
    search_fields = ("title", "issuer")
