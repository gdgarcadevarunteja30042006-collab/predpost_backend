from pydantic import BaseModel

class SensorData(BaseModel):
    temperature: float
    vibration: float
    rpm_dev: float
    current_delta: float
    label: int = None  # Optional during inference
