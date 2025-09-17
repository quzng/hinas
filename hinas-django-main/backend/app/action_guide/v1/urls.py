from django.urls import include, path
from rest_framework.routers import DefaultRouter

from app.action_guide.v1.views import ActionGuideCommentViewSet, ActionGuideViewSet

router = DefaultRouter()
router.register("action_guide", ActionGuideViewSet)
router.register("action_guide_comment", ActionGuideCommentViewSet)

urlpatterns = [
    path("", include(router.urls)),
]
