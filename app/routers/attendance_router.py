
from fastapi import APIRouter, Depends

from sqlalchemy.orm import Session

from app.core.database import get_db

from app.models.attendance import Attendance


router = APIRouter(

    prefix="/attendance",

    tags=["Attendance"]

)


# =========================
# ADD ATTENDANCE
# =========================

@router.post("/add")

def add_attendance(

    hall_ticket: str,

    student_name: str,

    branch: str,

    year: str,

    semester: str,

    month: str,

    total_classes: int,

    attended_classes: int,

    db: Session = Depends(get_db)

):

    percentage = (

        attended_classes / total_classes

    ) * 100


    new_attendance = Attendance(

        hall_ticket=hall_ticket,

        student_name=student_name,

        branch=branch,

        year=year,

        semester=semester,

        month=month,

        total_classes=total_classes,

        attended_classes=attended_classes,

        percentage=percentage

    )


    db.add(new_attendance)

    db.commit()

    db.refresh(new_attendance)


    return {

        "message": "Attendance Saved Successfully"

    }


# =========================
# GET ALL
# =========================

@router.get("/")

def get_attendance(

    db: Session = Depends(get_db)

):

    attendance = db.query(Attendance).all()

    return attendance


# =========================
# DELETE
# =========================

@router.delete("/delete/{id}")

def delete_attendance(

    id: int,

    db: Session = Depends(get_db)

):

    attendance = db.query(Attendance).filter(

        Attendance.id == id

    ).first()


    if attendance:

        db.delete(attendance)

        db.commit()

        return {

            "message": "Deleted"

        }


    return {

        "message": "Not Found"

    }

