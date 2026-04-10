from celery import shared_task

from service_layer_mongo.services import get_service_health


@shared_task(bind=True, max_retries=3)
def capture_health_snapshot(self):
    return get_service_health()