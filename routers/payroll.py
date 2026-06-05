from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import SessionLocal
import crud

router = APIRouter(
    prefix="/payroll",
    tags=["Payroll"]
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/{employee_id}/{month}/{year}")
def generate_salary(
    employee_id: int,
    month: int,
    year: int,
    db: Session = Depends(get_db)
):
    return crud.generate_salary(
        db,
        employee_id,
        month,
        year
    )