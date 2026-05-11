from django.apps import AppConfig


class AUsersConfig(AppConfig):
    name = 'apps.users'
    
    def ready(self):
        import apps.users.signals
