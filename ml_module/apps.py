from django.apps import AppConfig

class MlModuleConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'ml_module'

    def ready(self):
        import ml_module.signals 
