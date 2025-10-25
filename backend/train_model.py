import os
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
import joblib

# Load dataset
df = pd.read_csv("data/synthetic_dataset.csv")

# Features & labels
x = df[['temperature', 'vibration', 'rpm_dev', 'current_delta']]
y = df['label']

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(x, y, test_size=0.2, random_state=42)

# Train RandomForest
rf = RandomForestClassifier(n_estimators=100, random_state=42)
rf.fit(X_train, y_train)

# Evaluate
y_pred = rf.predict(X_test)
print("Classification Report:\n", classification_report(y_test, y_pred))

# ✅ Ensure model directory exists
model_dir = "backend/models"
os.makedirs(model_dir, exist_ok=True)

# Save model
joblib.dump(rf, os.path.join(model_dir, "rf.pkl"))
print(f"RandomForest model saved successfully at {model_dir}/rf.pkl")
