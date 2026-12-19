from django.db import models


class ChatMessage(models.Model):
    name = models.CharField("Ism", max_length=40, default="O‘quvchi")
    message = models.CharField("Xabar", max_length=1000)
    created_at = models.DateTimeField("Yuborilgan vaqt", auto_now_add=True)

    class Meta:
        verbose_name = "Chat xabari"
        verbose_name_plural = "Chat xabarlari"
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name}: {self.message[:40]}"
