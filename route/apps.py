from django.apps import AppConfig

class RouteConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'route'

    def ready(self):
        from .services.fuel_loader import fuel_service
        fuel_service.load_data()