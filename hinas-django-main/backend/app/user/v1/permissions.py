from rest_framework import permissions

from app.user.models import UserKindChoices


class UserPermission(permissions.BasePermission):
    def has_permission(self, request, view):
        if view.action in ["retrieve"]:
            return request.user.is_authenticated
        if view.action in ["list"]:
            return request.user.is_authenticated and request.user.kind in [
                UserKindChoices.ADMIN,
                UserKindChoices.DEVELOPER,
            ]
        if view.action in ["create", "destroy", "update", "partial_update"]:
            return request.user.is_authenticated and request.user.kind in [
                UserKindChoices.DEVELOPER,
            ]
        return True
