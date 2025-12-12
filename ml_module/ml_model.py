import pandas as pd
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler

# Modèle Isolation Forest prêt à l'emploi
scaler = StandardScaler()
# Exemple pour entraîner le modèle initialement
example_data = pd.DataFrame({
    'temperature': [22, 21, 23, 20, 24, 30, 21, 22, 23, 25, 40, 20, 21, 30, 22],
    'humidity': [60, 61, 59, 58, 61, 80, 59, 60, 62, 61, 45, 59, 60, 75, 60],
    'moisture': [50, 52, 48, 45, 55, 30, 49, 51, 53, 50, 20, 47, 50, 35, 52]
})
X_scaled = scaler.fit_transform(example_data)
model = IsolationForest(contamination=0.2, random_state=42)
model.fit(X_scaled)

# Fonction réutilisable
def detect_anomalies(input_df):
    X_scaled = scaler.transform(input_df[['temperature', 'humidity', 'moisture']])
    predictions = model.predict(X_scaled)
    scores = model.decision_function(X_scaled) 
    input_df = input_df.copy()
    input_df['anomaly'] = predictions  # -1 = anomalie
    input_df['anomaly_score'] = scores
    return input_df
