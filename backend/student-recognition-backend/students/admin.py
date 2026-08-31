from django.contrib import admin

from .models import (
    Student,
    RecognitionHistory
)


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):

    list_display = (
        "student_id",
        "name",
        "department",
        "year",
        "email",
        "created_at",
    )

    search_fields = (
        "student_id",
        "name",
        "email",
    )


@admin.register(RecognitionHistory)
class RecognitionHistoryAdmin(admin.ModelAdmin):

    list_display = (
        "student",
        "date",
        "time",
        "status",
    )

    list_filter = (
        "status",
        "date",
    )