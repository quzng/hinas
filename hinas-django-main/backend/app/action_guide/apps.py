from django.apps import AppConfig


class ActionGuideConfig(AppConfig):
    name = "app.action_guide"

    def ready(self):
        import app.action_guide.signals
