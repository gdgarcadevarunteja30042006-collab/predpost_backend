from backend.services.db_service import alerts_col

def compute_health_score(sensor_data, model):
    features = [[sensor_data['temperature'], sensor_data['vibration'],
                sensor_data['rpm_dev'], sensor_data['current_delta']]]
    prob = model.predict_proba(features)[0][1]
    if prob > 0.7:
        risk = "High"
    elif prob > 0.4:
        risk = "Medium"
    else:
        risk = "Low"
    return round(prob, 2), risk

def generate_alert(sensor_data, risk_level):
    alert = dict(sensor_data)
    alert["risk_level"] = risk_level
    alerts_col.insert_one(alert)
