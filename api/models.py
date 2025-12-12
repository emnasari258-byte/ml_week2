from django.db import models

# Modèle pour les relevés de capteurs
class SensorReading(models.Model):
    SENSOR_TYPES = [
        ('temperature', 'Temperature'),
        ('humidity', 'Humidity'),
        ('moisture', 'Soil Moisture'),
    ]

    plot = models.CharField(max_length=100)  # ou ForeignKey vers FieldPlot si tu as ce modèle
    sensor_type = models.CharField(max_length=20, choices=SENSOR_TYPES)
    temperature = models.FloatField(null=True, blank=True)
    humidity = models.FloatField(null=True, blank=True)
    moisture = models.FloatField(null=True, blank=True)
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.plot} - {self.sensor_type} - {self.timestamp}"

# Modèle pour les anomalies détectées
class AnomalyEvent(models.Model):
    SEVERITY_LEVELS = [
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High'),
    ]

    plot = models.CharField(max_length=100)  # ou ForeignKey vers FieldPlot si tu as ce modèle
    anomaly_type = models.CharField(max_length=50)
    severity = models.CharField(max_length=10, choices=SEVERITY_LEVELS)
    model_confidence = models.FloatField()
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.plot} - {self.anomaly_type} - {self.severity}"
