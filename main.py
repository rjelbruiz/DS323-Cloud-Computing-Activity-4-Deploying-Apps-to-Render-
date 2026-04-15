from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class StudentData(BaseModel):
    study_hours: float
    attendance_rate: float

@app.get("/")
def home():
    return {"message": "Welcome!"}

# Ensure this @app.post line exists exactly above your function
@app.post("/predict")
def predict_grade(data: StudentData):
    estimated_grade = (data.study_hours * 0.6) + (data.attendance_rate * 0.4)
    return {"estimated_grade": round(estimated_grade, 2)}
