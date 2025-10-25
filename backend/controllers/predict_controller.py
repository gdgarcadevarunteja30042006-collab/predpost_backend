import joblib
import numpy as np
from datetime import datetime
from backend.services.db_service import sensor_collection
from backend.models.sensor_data_model import SensorData

# Load trained ML model
model = joblib.load("backend/models/rf.pkl")

def predict_and_store(data: SensorData):
    # Convert input to NumPy array
    X = np.array([[data.temperature, data.vibration, data.rpm_dev, data.current_delta]])

    # Predict health status (0 = Normal, 1 = Fault)
    prediction = int(model.predict(X)[0])

    # Prepare record for MongoDB
    record = data.dict()
    record["prediction"] = prediction
    record["timestamp"] = datetime.utcnow()

    # Insert into MongoDB with error handling
    try:
        sensor_collection.insert_one(record)
        print("Inserted record:", record)
        status = "Data stored successfully"
    except Exception as e:
        print(f"Database error: {e}")
        status = "Prediction made but data storage failed"

    return {"prediction": prediction, "status": status}
