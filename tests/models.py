from django.db import models


class Quiz(models.Model):
    title = models.CharField("Test nomi", max_length=160)
    description = models.TextField("Tavsif", blank=True)
    question = models.CharField("Savol", max_length=500)
    option_a = models.CharField("A javobi", max_length=250)
    option_b = models.CharField("B javobi", max_length=250)
    option_c = models.CharField("C javobi", max_length=250)
    option_d = models.CharField("D javobi", max_length=250)
    correct_answer = models.CharField(
        "To‘g‘ri javob", max_length=1,
        choices=[("a", "A"), ("b", "B"), ("c", "C"), ("d", "D")],
    )
    created_at = models.DateTimeField("Yaratilgan vaqt", auto_now_add=True)

    class Meta:
        verbose_name = "Test"
        verbose_name_plural = "Testlar"
        ordering = ["-created_at"]

    def get_options(self):
        return [("a", self.option_a), ("b", self.option_b), ("c", self.option_c), ("d", self.option_d)]

    def __str__(self):
        return self.title


class QuizAttempt(models.Model):
    quiz = models.ForeignKey(Quiz, on_delete=models.CASCADE, related_name="attempts")
    answer = models.CharField("Tanlangan javob", max_length=1)
    score = models.PositiveSmallIntegerField("Natija", default=0)
    created_at = models.DateTimeField("Ishlangan vaqt", auto_now_add=True)

    class Meta:
        verbose_name = "Test natijasi"
        verbose_name_plural = "Test natijalari"
        ordering = ["-created_at"]
