from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db

from app.models.exam import Exam
from app.models.seating import Seating
from app.models.user import User

router = APIRouter(
    prefix="/user",
    tags=["User"]
)


@router.get("/profile/{user_id}")
def get_profile(
    user_id: int,
    db: Session = Depends(get_db)
):

    user = db.query(User).filter(
        User.id == user_id
    ).first()

    return user


@router.get("/exams")
def get_exams(
    db: Session = Depends(get_db)
):

    exams = db.query(Exam).all()

    return exams


@router.get("/seating")
def get_seating(
    db: Session = Depends(get_db)
):

    seating = db.query(Seating).all()

    return seating