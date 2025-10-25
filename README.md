# Predictive Maintenance System

A FastAPI-based predictive maintenance system that uses machine learning to predict equipment failures based on sensor data.

## Features

- Predict equipment health status using Random Forest model
- Store sensor data and predictions in MongoDB
- RESTful API for predictions
- Synthetic data generation for training

## Prerequisites

- Python 3.8+
- MongoDB (local or cloud instance)

## Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd predictive_maintenance
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Set up environment variables:
   - Copy `.env` and update `MONGO_URI` if needed.

4. Ensure MongoDB is running locally or update `.env` with your cloud URI.

## Usage

### Train the Model

Run the training script to generate and train the model:

```bash
cd backend
python train_model.py
```

This will:
- Generate synthetic data if not present
- Train a Random Forest classifier
- Save the model to `backend/models/rf.pkl`

### Run the API

Start the FastAPI server:

```bash
uvicorn backend.main:app --reload
```

The API will be available at `http://127.0.0.1:8000`

### API Endpoints

- `GET /` - Welcome message
- `POST /predict` - Predict equipment health

#### Example Prediction Request

```bash
curl -X POST "http://127.0.0.1:8000/predict" \
     -H "Content-Type: application/json" \
     -d '{
       "temperature": 65.0,
       "vibration": 1.5,
       "rpm_dev": 100.0,
       "current_delta": 0.8
     }'
```

Response:
```json
{
  "prediction": 0,
  "status": "Data stored successfully"
}
```

## Project Structure

```
predictive_maintenance/
├── backend/
│   ├── main.py                 # FastAPI app
│   ├── train_model.py          # Model training script
│   ├── utils.py                # Utility functions
│   ├── database.py             # (Unused, can be removed)
│   ├── controllers/
│   │   └── predict_controller.py
│   ├── models/
│   │   ├── sensor_data_model.py
│   │   └── rf.pkl              # Trained model
│   ├── routes/
│   │   └── api_routes.py
│   └── services/
│       └── db_service.py       # Database connection
├── data/
│   ├── generate_synthetic_data.py
│   └── synthetic_dataset.csv
├── .env                        # Environment variables
├── requirements.txt            # Python dependencies
└── README.md
```

## Data Format

Sensor data should include:
- `temperature`: Equipment temperature (°C)
- `vibration`: Vibration level
- `rpm_dev`: Deviation from nominal RPM
- `current_delta`: Deviation from nominal current

## Model Details

- Algorithm: Random Forest Classifier
- Features: temperature, vibration, rpm_dev, current_delta
- Target: Binary classification (0 = Normal, 1 = Fault)

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make changes and test
4. Submit a pull request

## License

MIT License
