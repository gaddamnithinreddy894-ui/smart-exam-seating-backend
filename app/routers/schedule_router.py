
from fastapi import APIRouter, Depends

from sqlalchemy.orm import Session

from app.core.database import get_db

from app.models.schedule import Schedule


router = APIRouter(

    prefix="/schedule",

    tags=["Schedule"]

)


# =========================
# ADD SCHEDULE
# =========================

@router.post("/add")

def add_schedule(

    branch: str,

    year: str,

    semester: str,

    subject_code: str,

    subject_name: str,

    exam_date: str,

    exam_time: str,

    db: Session = Depends(get_db)

):

    new_schedule = Schedule(

        branch=branch,

        year=year,

        semester=semester,

        subject_code=subject_code,

        subject_name=subject_name,

        exam_date=exam_date,

        exam_time=exam_time

    )


    db.add(new_schedule)

    db.commit()

    db.refresh(new_schedule)


    return {

        "message": "Schedule Added Successfully"

    }


# =========================
# GET ALL SCHEDULES
# =========================

@router.get("/")

def get_schedules(

    db: Session = Depends(get_db)

):

    schedules = db.query(Schedule).all()

    return schedules


# =========================
# DELETE SCHEDULE
# =========================

@router.delete("/delete/{id}")

def delete_schedule(

    id: int,

    db: Session = Depends(get_db)

):

    schedule = db.query(Schedule).filter(

        Schedule.id == id

    ).first()


    if schedule:

        db.delete(schedule)

        db.commit()

        return {

            "message": "Deleted Successfully"

        }


    return {

        "message": "Schedule Not Found"

    }

