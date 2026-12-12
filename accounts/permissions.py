from rest_framework.permissions import BasePermission


class IsAdminGroup(BasePermission):
    message = "Only Admin users can access this endpoint."

    def has_permission(self, request, view):
        return (
            request.user
            and request.user.is_authenticated
            and request.user.groups.filter(name="Admin").exists()
        )