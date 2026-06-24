from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.user import User


from app.models.exam import Exam
from app.models.seating import Seating

from app.core.security import hash_password

from app.utils.seat_generator import generate_seating


router = APIRouter(
    prefix="/admin",
    tags=["Admin"]
)


# GET ALL STUDENTS
@router.get("/students")
def get_students(
    db: Session = Depends(get_db)
):

    students = db.query(User).filter(
        User.role == "student"
    ).all()

    return students


# ADD STUDENT
@router.post("/add-student")
def add_student(
    name: str,
    email: str,
    password: str,
    db: Session = Depends(get_db)
):

    student = User(
        name=name,
        email=email,
        password=hash_password(password),
        role="student"
    )

    db.add(student)

    db.commit()

    return {
        "message": "Student Added Successfully"
    }


# GET EXAMS
@router.get("/exams")
def get_exams(
    db: Session = Depends(get_db)
):

    exams = db.query(Exam).all()

    return exams


# ADD EXAM
@router.post("/add-exam")
def add_exam(
    subject_name: str,
    exam_date: str,
    exam_time: str,
    room_number: str,
    db: Session = Depends(get_db)
):

    exam = Exam(
        subject_name=subject_name,
        exam_date=exam_date,
        exam_time=exam_time,
        room_number=room_number
    )

    db.add(exam)

    db.commit()

    return {
        "message": "Exam Added Successfully"
    }


# GET SEATING
@router.get("/seating")
def get_seating(
    db: Session = Depends(get_db)
):

    seating = db.query(Seating).all()

    return seating


# GENERATE SEATING
@router.post("/generate-seating")
def generate(
    db: Session = Depends(get_db)
):

    return generate_seating(db)