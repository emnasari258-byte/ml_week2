import pandas as pd
from .ml_model import detect_anomalies

def process_sensor_reading(reading):
    """
    reading : objet SensorReading Django
    Retourne : dictionnaire {'is_anomaly': True/False, 'score': float}
    """
    df = pd.DataFrame([{
        'temperature': reading.temperature,
        'humidity': reading.humidity,
        'moisture': reading.moisture
    }])
    result = detect_anomalies(df)
    is_anomaly = result['anomaly'].iloc[0] == -1
    score = result['anomaly_score'].iloc[0]
    return {'is_anomaly': is_anomaly, 'score': score}
