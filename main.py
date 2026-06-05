from fastapi import FastAPI
from database import Base, engine

from routers import employee
from routers import attendance
from routers import payroll

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Employee Attendance & Payroll Management System"
)

app.include_router(employee.router)
app.include_router(attendance.router)
app.include_router(payroll.router)