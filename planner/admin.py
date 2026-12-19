from django.contrib import admin
from .models import StudyTask


@admin.register(StudyTask)
class StudyTaskAdmin(admin.ModelAdmin):
    list_display = ("title", "due_date", "is_done", "created_at")
    list_filter = ("is_done", "due_date")
    search_fields = ("title",)
    list_editable = ("is_done",)
    date_hierarchy = "created_at"
    ordering = ("is_done", "due_date", "-created_at")
