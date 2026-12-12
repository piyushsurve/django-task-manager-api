from rest_framework import serializers
from .models import Task

class TaskSerializer(serializers.ModelSerializer):
    owner_username = serializers.CharField(
        source='owner.username',
        read_only=True
    )

    class Meta:
        model = Task
        fields = [
            'id',
            'title',
            'description',
            'status',
            'due_date',
            'created_at',
            'updated_at',
            'owner',
            'owner_username'
        ]

        read_only_fields = [
            'id',
            'created_at',
            'updated_at',
            'owner',
            'owner_username'
        ]