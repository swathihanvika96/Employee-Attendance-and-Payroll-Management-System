from pydantic import BaseModel
from datetime import date

class EmployeeCreate(BaseModel):
    name: str
    email: str
    department: str
    designation: str
    salary_per_day: float


class EmployeeResponse(EmployeeCreate):
    id: int

    class Config:
        from_attributes = True


class AttendanceCreate(BaseModel):
    employee_id: int
    attendance_date: date


class PayrollResponse(BaseModel):
    id: int
    employee_id: int
    month: int
    year: int
    days_present: int
    salary_amount: float

    class Config:
        from_attributes = True