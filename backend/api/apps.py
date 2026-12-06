"""Api configuration for the tasks app."""

from django.apps import AppConfig


class ApiConfig(AppConfig):
    """Api configuration for the tasks api."""

    default_auto_field = 'django.db.models.BigAutoField'
    name = 'api'
