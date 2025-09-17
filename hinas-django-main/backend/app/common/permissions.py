from rest_framework import permissions

from app.user.models import UserKindChoices


class IsAdmin(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.kind == UserKindChoices.ADMIN


class IsDeveloper(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.kind == UserKindChoices.DEVELOPER


class IsUser(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.kind == UserKindChoices.USER


class IsGuest(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.kind == UserKindChoices.GUEST
