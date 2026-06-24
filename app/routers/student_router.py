
from fastapi import APIRouter, Depends

from sqlalchemy.orm import Session

from app.core.database import get_db

from app.models.student import Student


router = APIRouter()


# =========================
# ADD STUDENT
# =========================

@router.post("/students/add")
def add_student(

    hall_ticket: str,
    name: str,
    branch: str,
    year: str,
    section: str,
    db: Session = Depends(get_db)

):

    new_student = Student(

        hall_ticket=hall_ticket,

        name=name,

        branch=branch,

        year=year,

        section=section
    )

    db.add(new_student)

    db.commit()

    db.refresh(new_student)

    return {

        "message": "Student Added Successfully"
    }


# =========================
# GET STUDENTS
# =========================

@router.get("/students")
def get_students(

    db: Session = Depends(get_db)

):

    students = db.query(Student).all()

    return students

