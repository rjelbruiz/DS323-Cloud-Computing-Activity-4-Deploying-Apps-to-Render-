#April 15, 2026
#
#Ross Jervin Lorenz B. Ruiz
#2023305556
#BS Data Science DS3A
#
#DS323 Cloud Computing
#Activity 4: Deploying FastAPI App to Render

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

#Input data structure
class StudentData(BaseModel):
    study_hours: float
    attendance_rate: float

def get_university_grade(percent: float):
    #Maps a percentage to USTP's numerical grading system
    if 97 <= percent <= 100:
        return 1.00, "Excellent"
    elif 94 <= percent < 97:
        return 1.25, "Excellent"
    elif 91 <= percent < 94:
        return 1.50, "Very Good"
    elif 88 <= percent < 91:
        return 1.75, "Very Good"
    elif 85 <= percent < 88:
        return 2.00, "Above Average"
    elif 82 <= percent < 85:
        return 2.25, "Above Average"
    elif 79 <= percent < 82:
        return 2.50, "Average"
    elif 76 <= percent < 79:
        return 2.75, "Average"
    elif percent == 75:
        return 3.00, "Passing"
    elif 72 <= percent < 75:
        return 3.25, "Conditional"
    elif 69 <= percent < 72:
        return 3.50, "Conditional"
    elif 66 <= percent < 69:
        return 3.75, "Failed"
    elif percent == 65:
        return 4.00, "Failed"
    else: #64% and below
        return 5.00, "Failed"

@app.get("/")
def home():
    return {"message": "University Grade Predictor API is Live!"}

@app.post("/predict")
def predict_grade(data: StudentData):
    #Logic: Assume 10 hours of study and 100% attendance yields a 100% score.
    #Cap the grade at 100% to prevent values less than 1.00 (100% grade is 1.00)
    calculated_percent = (data.study_hours * 6.0) + (data.attendance_rate * 0.4)
    final_percent = min(calculated_percent, 100.0)
    
    #Get the university-specific grade
    num_grade, description = get_university_grade(final_percent)
    
    return {
        "input": {
            "study_hours": data.study_hours,
            "attendance_rate": data.attendance_rate
        },
        "predicted_percentage": round(final_percent, 2),
        "numerical_grade": num_grade,
        "description": description
    }
