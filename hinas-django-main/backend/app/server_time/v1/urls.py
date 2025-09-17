from django.urls import include, path
from rest_framework.routers import DefaultRouter

from app.server_time.v1.views import ServerTimeViewSet

router = DefaultRouter()
router.register("server_time", ServerTimeViewSet, basename="server_time")

urlpatterns = [
    path("", include(router.urls)),
]
