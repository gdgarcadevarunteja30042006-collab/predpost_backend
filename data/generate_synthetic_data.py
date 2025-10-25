# data/generate_synthetic_data.py
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

np.random.seed(42)

# Number of samples
num_samples = 1000

# Initialize lists
temperature = []
vibration = []
rpm = []
current = []
rpm_dev = []
current_delta = []
label = []

# Simulate data
for i in range(num_samples):
    # Random timestamp
    timestamp = datetime.now() + timedelta(seconds=i)
    
    # Normal readings
    if np.random.rand() < 0.8:  # 80% normal
        temp = np.random.normal(60, 2)       # 60°C ±2
        vib = np.random.normal(1, 0.2)       # 1 ±0.2
        rpm_val = np.random.normal(1500, 50) # 1500 ±50
        curr = np.random.normal(4.5, 0.3)    # 4.5 ±0.3
        lbl = 0
    else:  # 20% failure
        temp = np.random.normal(90, 5)       # High temp
        vib = np.random.normal(3, 0.5)       # High vibration
        rpm_val = np.random.normal(1700, 70) # RPM deviation
        curr = np.random.normal(6, 0.5)      # High current
        lbl = 1

    # Compute derived features
    rpm_deviation = abs(rpm_val - 1500)
    current_delta_val = abs(curr - 4.5)

    # Append
    temperature.append(temp)
    vibration.append(vib)
    rpm.append(rpm_val)
    current.append(curr)
    rpm_dev.append(rpm_deviation)
    current_delta.append(current_delta_val)
    label.append(lbl)

# Create DataFrame
df = pd.DataFrame({
    'temperature': temperature,
    'vibration': vibration,
    'rpm_dev': rpm_dev,
    'current_delta': current_delta,
    'label': label
})

# Save CSV
df.to_csv("data/synthetic_dataset.csv", index=False)
print("Synthetic dataset created successfully!")
