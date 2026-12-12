
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from .models import Task
from .serializers import TaskSerializer
from .permissions import IsAdminOrOwner


class TaskViewSet(viewsets.ModelViewSet):

    serializer_class = TaskSerializer

    permission_classes = [
        IsAuthenticated,
        IsAdminOrOwner
    ]

    # Filter tasks by status
    filterset_fields = ['status']

    # Search tasks by title and description
    search_fields = ['title', 'description']

    # Allow sorting by these fields
    ordering_fields = [
        'title',
        'created_at',
        'updated_at',
        'due_date',
    ]

    # Default sorting: newest tasks first
    ordering = ['-created_at']

    def get_queryset(self):

        user = self.request.user

        is_admin = user.groups.filter(
            name='Admin'
        ).exists()

        if is_admin:

            # Admin can view all tasks
            queryset = Task.objects.all()

            # Admin can filter tasks by owner
            owner_id = self.request.query_params.get('owner')

            if owner_id:
                queryset = queryset.filter(
                    owner_id=owner_id
                )

            return queryset

        # Normal users can only view their own tasks
        return Task.objects.filter(owner=user)

    def perform_create(self, serializer):

        # Automatically assign logged-in user as task owner
        serializer.save(owner=self.request.user)
