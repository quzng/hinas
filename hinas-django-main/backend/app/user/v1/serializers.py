from django.contrib.auth import authenticate
from django.contrib.auth.hashers import make_password
from django.core.exceptions import ValidationError as DjangoValidationError
from django.db import transaction
from drf_spectacular.utils import extend_schema_serializer
from rest_framework import serializers
from rest_framework.exceptions import ValidationError
from rest_framework.validators import UniqueValidator
from rest_framework_simplejwt.tokens import RefreshToken

from app.user.models import User, UserKindChoices
from app.user.v1.examples import login_examples
from app.user.validators import validate_email, validate_password, validate_username

class UserSerializer(serializers.ModelSerializer):
    email = serializers.CharField(
        label="이메일",
        validators=[UniqueValidator(queryset=User.objects.all(), message="The Email you gave is already in use.")],
    )

    class Meta:
        model = User
        fields = [
            "id",
            "username",
            "email",
            "kind",
            "password",
            "display_password",
        ]
        extra_kwargs = {
            "username": {
                "validators": [
                    UniqueValidator(queryset=User.objects.all(), message="The ID you gave is already in use."),
                ]
            },
            "password": {
                "write_only": True,
            },
            "display_password": {"read_only": True},
        }

    def to_representation(self, instance):
        ret = super().to_representation(instance)
        if self.context["request"].user.kind == UserKindChoices.ADMIN and ret["kind"] == UserKindChoices.DEVELOPER:
            ret["display_password"] = "****"
        return ret

    def validate(self, attrs):
        errors = {}
        try:
            validate_username(attrs["username"])
        except DjangoValidationError as error:
            errors["username"] = list(error)
        try:
            validate_password(attrs["password"], User(username=attrs["username"]))
        except DjangoValidationError as error:
            errors["password"] = list(error)

        try:
            validate_email(attrs["email"])
        except DjangoValidationError as error:
            errors["email"] = list(error)

        if errors:
            raise ValidationError(errors)

        if attrs["kind"] == UserKindChoices.DEVELOPER:
            attrs["is_staff"] = True
            attrs["is_superuser"] = True
        else:
            attrs["is_staff"] = False
            attrs["is_superuser"] = False
        return attrs

    def create(self, validated_data):
        with transaction.atomic():
            user = User.objects.create_user(**validated_data, display_password=validated_data["password"])
        return user

    def update(self, instance, validated_data):
        password = validated_data.pop("password")
        instance.__dict__.update(
            **validated_data,
            password=make_password(password),
            display_password=password,
        )
        instance.save()
        return instance


@extend_schema_serializer(examples=login_examples)
class UserLoginSerializer(serializers.Serializer):
    username = serializers.CharField(write_only=True)
    password = serializers.CharField(write_only=True)
    access = serializers.CharField(read_only=True)
    refresh = serializers.CharField(read_only=True)

    @classmethod
    def get_token(cls, user):
        return RefreshToken.for_user(user)

    def validate(self, attrs):
        self.user = authenticate(
            request=self.context["request"],
            username=attrs["username"],
            password=attrs["password"],
        )
        if self.user:
            refresh = self.get_token(self.user)
        else:
            raise ValidationError(
                {
                    "username": ["인증정보가 일치하지 않습니다."],
                    "password": ["인증정보가 일치하지 않습니다."],
                }
            )

        data = dict()
        data["refresh"] = str(refresh)
        data["access"] = str(refresh.access_token)

        return data

    def create(self, validated_data):
        return validated_data
