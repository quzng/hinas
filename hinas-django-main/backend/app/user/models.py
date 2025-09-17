from django.contrib.auth.models import AbstractUser
from django.contrib.auth.models import UserManager as DjangoUserManager
from django.db import models


class UserManager(DjangoUserManager):
    def _create_user(self, username, password, **extra_fields):
        username = self.model.normalize_username(username)
        user = self.model(username=username, **extra_fields)
        user.set_password(password)
        user.save()
        return user

    def create_user(self, username=None, password=None, **extra_fields):
        extra_fields.setdefault("is_staff", False)
        extra_fields.setdefault("is_superuser", False)
        return self._create_user(username, password, **extra_fields)

    def create_superuser(self, username, password=None, **extra_fields):
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)
        extra_fields.setdefault("is_active", True)

        if extra_fields.get("is_staff") is not True:
            raise ValueError("Superuser must have is_staff=True.")
        if extra_fields.get("is_superuser") is not True:
            raise ValueError("Superuser must have is_superuser=True.")

        return self._create_user(username, password, **extra_fields)


class UserKindChoices(models.TextChoices):
    ADMIN = "Admin", "Admin"
    DEVELOPER = "Developer", "Developer"
    USER = "User", "User"
    GUEST = "Guest", "Guest"


class User(AbstractUser):
    first_name = None
    last_name = None
    email = models.EmailField(verbose_name="이메일")
    kind = models.CharField(
        verbose_name="유형",
        max_length=16,
        choices=UserKindChoices.choices,
        default=UserKindChoices.ADMIN,
    )
    display_password = models.CharField(verbose_name="비밀번호", max_length=16)

    USERNAME_FIELD = "username"
    REQUIRED_FIELDS = []  # 빈값 유지

    objects = UserManager()

    class Meta:
        db_table = "user"
        verbose_name = "유저"
        verbose_name_plural = verbose_name

    def __str__(self):
        return self.email
