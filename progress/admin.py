from django.contrib import admin
from .models import StudyRecord


@admin.register(StudyRecord)
class StudyRecordAdmin(admin.ModelAdmin):
    list_display = ("description", "kind", "created_at")
    list_filter = ("kind", "created_at")
    search_fields = ("description", "kind")
    date_hierarchy = "created_at"
    readonly_fields = ("kind", "description", "created_at")
    ordering = ("-created_at",)
