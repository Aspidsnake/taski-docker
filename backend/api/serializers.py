"""Serializer configuration for the tasks app."""

from rest_framework import serializers

from .models import Task


class TaskSerializer(serializers.ModelSerializer):
    """Serializer configuration for the tasks model."""

    class Meta:
        """Meta for serializer."""

        model = Task
        fields = ('id', 'title', 'description', 'completed')
