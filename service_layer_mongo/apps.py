from django.apps import AppConfig


class ServiceLayerMongoConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'service_layer_mongo'

    def ready(self):
        from service_layer_mongo import signals  # noqa: F401
