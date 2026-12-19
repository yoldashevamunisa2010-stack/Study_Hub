from django.contrib import admin
from .models import ChatMessage


@admin.register(ChatMessage)
class ChatMessageAdmin(admin.ModelAdmin):
    list_display = ("name", "message_preview", "created_at")
    list_filter = ("created_at",)
    search_fields = ("name", "message")
    date_hierarchy = "created_at"
    ordering = ("-created_at",)

    @admin.display(description="Xabar")
    def message_preview(self, obj):
        return obj.message[:90]
