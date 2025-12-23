from pydantic import BaseModel

class StudentData(BaseModel):
    weekly_self_study_hours: float
    attendance_percentage: float
    class_participation: float