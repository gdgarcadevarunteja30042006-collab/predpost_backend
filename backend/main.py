from fastapi import FastAPI
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

from backend.routes.api_routes import router as api_router

app = FastAPI(title="Predictive Maintenance API")

# Include routes
app.include_router(api_router)

@app.get("/")
def root():
    return {"message": "Welcome to Predictive Maintenance System"}
