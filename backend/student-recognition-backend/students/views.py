from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Student, RecognitionHistory
from .serializers import (
    StudentSerializer,
    RecognitionHistorySerializer
)


class StudentViewSet(viewsets.ModelViewSet):

    queryset = Student.objects.all().order_by("-id")

    serializer_class = StudentSerializer


class RecognitionHistoryViewSet(
    viewsets.ModelViewSet
):

    queryset = RecognitionHistory.objects.all().order_by("-id")

    serializer_class = RecognitionHistorySerializer


@api_view(["GET"])
def dashboard(request):

    total_students = Student.objects.count()

    total_recognitions = (
        RecognitionHistory.objects.count()
    )

    recognized_students = (
        RecognitionHistory.objects
        .filter(status="Recognized")
        .count()
    )

    return Response({
        "total_students": total_students,
        "total_recognitions": total_recognitions,
        "recognized_students": recognized_students,
    })