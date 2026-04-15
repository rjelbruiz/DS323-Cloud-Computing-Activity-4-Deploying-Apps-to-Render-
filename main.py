from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# Data structure for input
class StudentData(BaseModel):
    study_hours: float
    attendance_rate: float

@app.get("/")
def home():
    return {"message": "Welcome to the Student Predictor API!"}

@app.post("/predict")
def predict_grade(data: StudentData):
    # Placeholder for the ML logic (e.g., a k-NN result)
    # Simple logic: Grade = (Hours * 0.6) + (Attendance * 0.4)
    estimated_grade = (data.study_hours * 0.6) + (data.attendance_rate * 0.4)
    
    return {
        "input": data,
        "estimated_grade": round(estimated_grade, 2),
        "status": "Success"
    }