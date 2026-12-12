from django.contrib.auth.models import User, Group
from django.shortcuts import get_object_or_404

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated

from .permissions import IsAdminGroup


class UserListView(APIView):
    permission_classes = [IsAuthenticated, IsAdminGroup]

    def get(self, request):
        users = User.objects.all().order_by("id")

        user_data = []

        for user in users:
            if user.groups.filter(name="Admin").exists():
                role = "Admin"
            elif user.groups.filter(name="User").exists():
                role = "User"
            else:
                role = "No Role"

            user_data.append({
                "id": user.id,
                "username": user.username,
                "email": user.email,
                "role": role,
                "is_superuser": user.is_superuser,
            })

        return Response(user_data)


class AssignRoleView(APIView):
    permission_classes = [IsAuthenticated, IsAdminGroup]

    def post(self, request, user_id):
        user = get_object_or_404(User, id=user_id)

        # Prevent Admin from changing their own role
        if user.id == request.user.id:
            return Response(
                {"error": "You cannot change your own role."},
                status=status.HTTP_403_FORBIDDEN
            )

        # Prevent changing Django superuser role
        if user.is_superuser:
            return Response(
                {"error": "Django superuser role cannot be changed."},
                status=status.HTTP_403_FORBIDDEN
            )

        role = request.data.get("role")

        if role not in ["Admin", "User"]:
            return Response(
                {"error": "Role must be Admin or User."},
                status=status.HTTP_400_BAD_REQUEST
            )

        group = get_object_or_404(Group, name=role)

        user.groups.remove(
            *Group.objects.filter(name__in=["Admin", "User"])
        )
        user.groups.add(group)

        return Response({
            "message": f"{user.username} is now assigned the {role} role."
        })
