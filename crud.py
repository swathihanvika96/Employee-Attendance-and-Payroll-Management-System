from sqlalchemy.orm import Session
from models import Employee, Attendance, Payroll

# Employee

def create_employee(db: Session, employee):
    db_employee = Employee(**employee.dict())
    db.add(db_employee)
    db.commit()
    db.refresh(db_employee)
    return db_employee


def get_employees(db: Session):
    return db.query(Employee).all()


# Attendance

def mark_attendance(db: Session, attendance):
    existing = db.query(Attendance).filter(
        Attendance.employee_id == attendance.employee_id,
        Attendance.attendance_date == attendance.attendance_date
    ).first()

    if existing:
        return None

    record = Attendance(**attendance.dict())
    db.add(record)
    db.commit()
    db.refresh(record)
    return record


# Payroll

def generate_salary(db: Session, employee_id: int, month: int, year: int):

    employee = db.query(Employee).filter(
        Employee.id == employee_id
    ).first()

    if not employee:
        return None

    existing = db.query(Payroll).filter(
        Payroll.employee_id == employee_id,
        Payroll.month == month,
        Payroll.year == year
    ).first()

    if existing:
        return existing

    attendance_count = db.query(Attendance).filter(
        Attendance.employee_id == employee_id
    ).count()

    salary = attendance_count * employee.salary_per_day

    payroll = Payroll(
        employee_id=employee_id,
        month=month,
        year=year,
        days_present=attendance_count,
        salary_amount=salary
    )

    db.add(payroll)
    db.commit()
    db.refresh(payroll)

    return payroll