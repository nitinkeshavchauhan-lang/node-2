from django.apps import AppConfig


class RegistrationManagementConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "registration_management"
    verbose_name = "Registration Management"

    def ready(self):
        import registration_management.utils.resources.signals  # noqa

        return super().ready()
