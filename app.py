from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
import joblib 
import numpy as np

# Load model
model = joblib.load('random_forest_model.pkl')

app = FastAPI()

# Setup templates
templates = Jinja2Templates(directory="templates")

class StudentData(BaseModel):
    weekly_self_study_hours: float
    attendance_percentage: float
    class_participation: float

@app.post("/predict")
def predict_performance(data: StudentData):
    # Prepare input
    input_data = np.array([[
        data.weekly_self_study_hours,
        data.attendance_percentage,
        data.class_participation
    ]])

    # Make prediction
    prediction = model.predict(input_data)[0]
    
    return {
        "predicted_score": round(prediction, 2),
        "inputs": data.dict()
    }

@app.get("/")
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})