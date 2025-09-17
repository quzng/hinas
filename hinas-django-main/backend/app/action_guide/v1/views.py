import json

import redis
from django.conf import settings
from django.utils import timezone
from drf_spectacular.utils import extend_schema, extend_schema_view
from rest_framework import mixins
from rest_framework.response import Response
from rest_framework.viewsets import GenericViewSet

from app.action_guide.models import ActionGuide
from app.action_guide.v1.filters import ActionGuideFilter
from app.action_guide.v1.serializers import ActionGuideSerializer
from app.action_guide.v1.permissions import ActionGuidePermission
from app.action_guide.models import ActionGuideComment
from app.action_guide.v1.serializers import ActionGuideCommentSerializer
from app.action_guide.v1.filters import ActionGuideCommentFilter
from app.action_guide.v1.permissions import ActionGuideCommentPermission

@extend_schema_view(
    list=extend_schema(summary="ActionGuide 목록 조회"),
)
class ActionGuideViewSet(
    mixins.ListModelMixin,
    mixins.CreateModelMixin,
    mixins.UpdateModelMixin,
    GenericViewSet,
):
    queryset = ActionGuide.objects.all()
    serializer_class = ActionGuideSerializer
    filter_class = ActionGuideFilter
    permission_classes = [ActionGuidePermission]

class ActionGuideCommentViewSet(
    mixins.CreateModelMixin,
    mixins.ListModelMixin,
    GenericViewSet,
):
    queryset = ActionGuideComment.objects.all()
    serializer_class = ActionGuideCommentSerializer
    filter_class = ActionGuideCommentFilter
    permission_classes = [ActionGuideCommentPermission]
