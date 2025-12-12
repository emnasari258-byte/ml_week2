from django.db.models.signals import post_save
from django.dispatch import receiver
from .utils import process_sensor_reading
from api.models import SensorReading, AnomalyEvent  # adapte selon ton projet

@receiver(post_save, sender=SensorReading)
def detect_anomaly_signal(sender, instance, created, **kwargs):
    if created:
        result = process_sensor_reading(instance)
        if result['is_anomaly']:
            AnomalyEvent.objects.create(
                plot=instance.plot,
                anomaly_type='sensor_anomaly',
                severity='medium',  # ou calculé selon score
                model_confidence=result['score']
            )
