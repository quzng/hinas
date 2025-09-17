from drf_spectacular.utils import extend_schema, extend_schema_view
from rest_framework import mixins, status
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.viewsets import GenericViewSet
from rest_framework_simplejwt.exceptions import InvalidToken, TokenError
from rest_framework_simplejwt.serializers import TokenRefreshSerializer

from app.common.pagination import LimitOffsetPagination
from app.user.models import User
from app.user.v1.permissions import UserPermission
from app.user.v1.serializers import UserLoginSerializer, UserSerializer


@extend_schema_view(
    list=extend_schema(summary="유저 목록 조회"),
    create=extend_schema(summary="유저 생성"),
    retrieve=extend_schema(summary="유저 상세 조회"),
    update=extend_schema(summary="유저 수정"),
    partial_update=extend_schema(exclude=True),
    destroy=extend_schema(summary="유저 삭제"),
    login=extend_schema(summary="유저 로그인"),
    refresh=extend_schema(summary="유저 리프레시"),
)
class UserViewSet(
    mixins.ListModelMixin,
    mixins.CreateModelMixin,
    mixins.RetrieveModelMixin,
    mixins.UpdateModelMixin,
    mixins.DestroyModelMixin,
    GenericViewSet,
):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [UserPermission]
    pagination_class = LimitOffsetPagination
    lookup_value_regex = ".+"

    def get_object(self):
        if self.kwargs.get("pk") == "me":
            return self.request.user
        return super().get_object()

    def get_permissions(self):
        if self.kwargs.get("pk") == "me":
            return [IsAuthenticated()]
        return super().get_permissions()

    def _create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    @action(methods=["POST"], detail=False, serializer_class=UserLoginSerializer)
    def login(self, request, *args, **kwargs):
        return self._create(request, *args, **kwargs)

    @action(methods=["POST"], detail=False, serializer_class=TokenRefreshSerializer)
    def refresh(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        try:
            serializer.is_valid(raise_exception=True)
        except TokenError as e:
            raise InvalidToken(e.args[0])
        return Response(serializer.validated_data, status=status.HTTP_200_OK)
