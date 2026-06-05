from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal
import crud, schemas

router = APIRouter(
    prefix="/attendance",
    tags=["Attendance"]
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/")
def mark_attendance(
    attendance: schemas.AttendanceCreate,
    db: Session = Depends(get_db)
):
    result = crud.mark_attendance(db, attendance)

    if not result:
        raise HTTPException(
            status_code=400,
            detail="Attendance already marked"
        )

    return result