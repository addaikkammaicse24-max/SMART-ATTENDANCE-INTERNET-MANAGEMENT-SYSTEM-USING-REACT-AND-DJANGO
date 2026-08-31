from rest_framework import serializers

from .models import Student, RecognitionHistory


class StudentSerializer(serializers.ModelSerializer):

    photo = serializers.ImageField(
        required=False,
        allow_null=True
    )

    class Meta:
        model = Student

        fields = [
            "id",
            "student_id",
            "name",
            "department",
            "year",
            "email",
            "photo",
            "created_at",
        ]


class RecognitionHistorySerializer(
    serializers.ModelSerializer
):

    student_name = serializers.CharField(
        source="student.name",
        read_only=True
    )

    student_id = serializers.CharField(
        source="student.student_id",
        read_only=True
    )

    class Meta:
        model = RecognitionHistory

        fields = [
            "id",
            "student_id",
            "student_name",
            "date",
            "time",
            "status",
        ]