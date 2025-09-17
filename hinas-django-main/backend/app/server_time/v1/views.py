from django.utils import timezone
from drf_spectacular.utils import extend_schema, extend_schema_view
from rest_framework import mixins
from rest_framework.response import Response
from rest_framework.viewsets import GenericViewSet

from app.server_time.v1.permissions import ServerTimePermission
from app.server_time.v1.serializers import ServerTimeSerializer


@extend_schema_view(
    retrieve=extend_schema(summary="ServerTime 상세 조회"),
)
class ServerTimeViewSet(
    mixins.RetrieveModelMixin,
    GenericViewSet,
):
    serializer_class = ServerTimeSerializer
    permission_classes = [ServerTimePermission]
    lookup_value_regex = "me"

    def retrieve(self, request, *args, **kwargs):
        serializer = self.get_serializer({"current": timezone.now()})
        return Response(serializer.data)
