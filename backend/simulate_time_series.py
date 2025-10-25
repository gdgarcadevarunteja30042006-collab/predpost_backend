import time
import random
import sys
import os
from datetime import datetime

# Add backend to path
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from backend.services.db_service import sensor_collection
from backend.controllers.predict_controller import predict_and_store
from backend.models.sensor_data_model import SensorData

# Threshold for data retention (e.g., keep only last 1000 records per machine)
MAX_RECORDS_PER_MACHINE = 1000

def generate_sensor_data(machine_id: str):
    """Generate synthetic sensor data for a machine."""
    # Normal operation with occasional anomalies
    if random.random() < 0.8:  # 80% normal
        temperature = random.normalvariate(60, 2)
        vibration = random.normalvariate(1, 0.2)
        rpm_dev = random.normalvariate(0, 10)
        current_delta = random.normalvariate(0, 0.1)
    else:  # 20% anomaly
        temperature = random.normalvariate(90, 5)
        vibration = random.normalvariate(3, 0.5)
        rpm_dev = random.normalvariate(100, 20)
        current_delta = random.normalvariate(1, 0.2)

    return SensorData(
        temperature=round(temperature, 2),
        vibration=round(vibration, 2),
        rpm_dev=round(rpm_dev, 2),
        current_delta=round(current_delta, 2)
    )

def manage_data_retention(machine_id: str):
    """Delete oldest records if threshold exceeded (FCFS - First Come First Served)."""
    count = sensor_collection.count_documents({"machine_id": machine_id})
    if count >= MAX_RECORDS_PER_MACHINE:
        # Find and delete the oldest record for this machine
        oldest_record = sensor_collection.find_one({"machine_id": machine_id}, sort=[("_id", 1)])
        if oldest_record:
            sensor_collection.delete_one({"_id": oldest_record["_id"]})
            print(f"Deleted oldest record for machine {machine_id}")

def simulate_machine(machine_id: str, interval_seconds: int = 5):
    """Simulate continuous data generation for a machine."""
    print(f"Starting simulation for machine {machine_id}")
    while True:
        try:
            # Generate and predict
            data = generate_sensor_data(machine_id)
            data_dict = data.dict()
            data_dict["machine_id"] = machine_id
            data_dict["timestamp"] = datetime.utcnow()

            # Store prediction
            result = predict_and_store(data)
            print(f"Machine {machine_id}: {result}")

            # Manage data retention
            manage_data_retention(machine_id)

            # Wait before next reading
            time.sleep(interval_seconds)

        except KeyboardInterrupt:
            print(f"Stopping simulation for machine {machine_id}")
            break
        except Exception as e:
            print(f"Error in simulation for machine {machine_id}: {e}")
            time.sleep(interval_seconds)

if __name__ == "__main__":
    # Simulate multiple machines
    import threading

    machines = ["machine_1", "machine_2", "machine_3"]
    threads = []

    for machine in machines:
        t = threading.Thread(target=simulate_machine, args=(machine,))
        threads.append(t)
        t.start()

    # Wait for all threads
    for t in threads:
        t.join()
