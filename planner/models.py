from django.db import models


class StudyTask(models.Model):
    title = models.CharField("Vazifa", max_length=200)
    due_date = models.DateField("Muddat", null=True, blank=True)
    is_done = models.BooleanField("Bajarildi", default=False)
    created_at = models.DateTimeField("Yaratilgan vaqt", auto_now_add=True)

    class Meta:
        verbose_name = "O?quv vazifasi"
        verbose_name_plural = "O?quv vazifalari"
        ordering = ["is_done", "due_date", "-created_at"]

    def __str__(self):
        return self.title
