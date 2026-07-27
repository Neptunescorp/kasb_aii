from django.db import models
from students.models import Student
from teachers.models import Teacher


class Behavior(models.Model):

    RATING = [
        (1, "1"),
        (2, "2"),
        (3, "3"),
        (4, "4"),
        (5, "5"),
    ]

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,
        related_name="behaviors",
        verbose_name="Bola",
    )

    teacher = models.ForeignKey(
        Teacher,
        on_delete=models.SET_NULL,
        null=True,
        verbose_name="O'qituvchi",
    )

    date = models.DateField(
        auto_now_add=True,
        verbose_name="Sana",
    )

    communication = models.IntegerField(
        choices=RATING,
        verbose_name="Muloqot qobiliyati",
    )

    confidence = models.IntegerField(
        choices=RATING,
        verbose_name="O'ziga ishonch",
    )

    creativity = models.IntegerField(
        choices=RATING,
        verbose_name="Ijodkorlik",
    )

    teamwork = models.IntegerField(
        choices=RATING,
        verbose_name="Jamoada ishlash",
    )

    leadership = models.IntegerField(
        choices=RATING,
        verbose_name="Yetakchilik",
    )

    emotional_control = models.IntegerField(
        choices=RATING,
        verbose_name="Hissiyotlarni boshqarish",
    )

    problem_solving = models.IntegerField(
        choices=RATING,
        verbose_name="Muammoni hal qilish",
    )

    teacher_notes = models.TextField(
        blank=True,
        verbose_name="O'qituvchi izohi",
    )

    ai_report = models.TextField(
        blank=True,
        editable=False,
        verbose_name="Sun'iy intellekt hisoboti",
    )

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)

        from .ai import generate_progress_report

        report = generate_progress_report(self)

        if self.ai_report != report:
            self.ai_report = report
            super().save(update_fields=["ai_report"])

    def __str__(self):
        return f"{self.student} - {self.date}"

    class Meta:
        verbose_name = "Xulq-atvor bahosi"
        verbose_name_plural = "Xulq-atvor baholari"
        ordering = ["-date"]