from fastapi import APIRouter, Query
from backend.models.sensor_data_model import SensorData
from backend.controllers.predict_controller import predict_and_store
from backend.controllers.data_controller import get_sensor_data_paginated

router = APIRouter()

@router.post("/predict")
def predict_sensor_data(data: SensorData):
    return predict_and_store(data)

@router.get("/sensor-data")
def get_sensor_data(page: int = Query(1, ge=1), limit: int = Query(10, ge=1, le=100)):
    return get_sensor_data_paginated(page, limit)
