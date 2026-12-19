from django.contrib import admin
from .models import Quiz, QuizAttempt


@admin.register(Quiz)
class QuizAdmin(admin.ModelAdmin):
    list_display = ("title", "correct_answer", "created_at")
    list_filter = ("created_at",)
    search_fields = ("title", "description", "question")
    date_hierarchy = "created_at"
    ordering = ("-created_at",)


@admin.register(QuizAttempt)
class QuizAttemptAdmin(admin.ModelAdmin):
    list_display = ("quiz", "answer", "score", "created_at")
    list_filter = ("score", "created_at")
    search_fields = ("quiz__title",)
    date_hierarchy = "created_at"
    readonly_fields = ("quiz", "answer", "score", "created_at")
    ordering = ("-created_at",)
