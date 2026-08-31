from django.urls import path, include

from rest_framework.routers import DefaultRouter

from .views import (
    StudentViewSet,
    RecognitionHistoryViewSet,
    dashboard
)


router = DefaultRouter()

router.register(
    "students",
    StudentViewSet,
    basename="students"
)

router.register(
    "history",
    RecognitionHistoryViewSet,
    basename="history"
)


urlpatterns = [

    path(
        "",
        include(router.urls)
    ),

    path(
        "dashboard/",
        dashboard,
        name="dashboard"
    ),
]