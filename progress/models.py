from django.db import models


class StudyRecord(models.Model):
    kind = models.CharField("Faoliyat turi", max_length=40)
    description = models.CharField("Tavsif", max_length=200)
    created_at = models.DateTimeField("Sana", auto_now_add=True)

    class Meta:
        verbose_name = "Faollik yozuvi"
        verbose_name_plural = "Faollik yozuvlari"
        ordering = ["-created_at"]
