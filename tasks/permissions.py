
from rest_framework.permissions import BasePermission


class IsAdminOrOwner(BasePermission):

    def has_permission(self, request, view):

        user = request.user

        # Check whether user has an assigned role
        return (
            user.groups.filter(
                name__in=['Admin', 'User']
            ).exists()
        )

    def has_object_permission(self, request, view, obj):

        is_admin = request.user.groups.filter(
            name='Admin'
        ).exists()

        if is_admin:
            return True

        return obj.owner == request.user
