from django.db import models
from classrooms.models import Classroom


class Student(models.Model):

    GENDER_CHOICES = [
        ("O'g'il bola", "O'g'il bola"),
        ("Qiz bola", "Qiz bola"),
    ]

    first_name = models.CharField(
        max_length=100,
        verbose_name="Ismi"
    )

    last_name = models.CharField(
        max_length=100,
        verbose_name="Familiyasi"
    )

    gender = models.CharField(
        max_length=20,
        choices=GENDER_CHOICES,
        verbose_name="Jinsi"
    )

    date_of_birth = models.DateField(
        verbose_name="Tug'ilgan sanasi"
    )

    parent_name = models.CharField(
        max_length=100,
        verbose_name="Ota-onasining ismi"
    )

    parent_phone = models.CharField(
        max_length=20,
        verbose_name="Ota-onasining telefoni"
    )

    address = models.TextField(
        verbose_name="Manzili"
    )

    classroom = models.ForeignKey(
        Classroom,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name="Sinfi"
    )

    photo = models.ImageField(
        upload_to="students/",
        blank=True,
        null=True,
        verbose_name="Rasmi"
    )

    is_active = models.BooleanField(
        default=True,
        verbose_name="Faol holatda"
    )

    def __str__(self):
        return f"{self.first_name} {self.last_name}"