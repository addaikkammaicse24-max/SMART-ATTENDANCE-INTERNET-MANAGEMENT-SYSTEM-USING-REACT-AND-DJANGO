from django.db import models


class Student(models.Model):
    student_id = models.CharField(
        max_length=50,
        unique=True
    )

    name = models.CharField(
        max_length=100
    )

    department = models.CharField(
        max_length=100
    )

    year = models.CharField(
        max_length=20
    )

    email = models.EmailField()

    photo = models.ImageField(
        upload_to="students/",
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.student_id} - {self.name}"


class RecognitionHistory(models.Model):

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,
        related_name="recognitions"
    )

    date = models.DateField(
        auto_now_add=True
    )

    time = models.TimeField(
        auto_now_add=True
    )

    status = models.CharField(
        max_length=30,
        default="Recognized"
    )

    def __str__(self):
        return (
            f"{self.student.name} - "
            f"{self.date} - "
            f"{self.time}"
        )