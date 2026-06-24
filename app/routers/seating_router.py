
from fastapi import APIRouter, Depends

from sqlalchemy.orm import Session

from app.core.database import get_db

from app.models.seating import Seating


router = APIRouter(
    prefix="/seating",
    tags=["Seating"]
)


# =========================
# ADD SEATING
# =========================

@router.post("/add")
def add_seating(

    hall_ticket: str,
    room_name: str,
    seat_number: str,
    branch: str,

    db: Session = Depends(get_db)

):

    seating = Seating(

        hall_ticket=hall_ticket,
        room_name=room_name,
        seat_number=seat_number,
        branch=branch

    )

    db.add(seating)

    db.commit()

    db.refresh(seating)

    return {

        "message": "Seating Saved Successfully"

    }


# =========================
# GET ALL SEATING
# =========================

@router.get("/")
def get_seating(

    db: Session = Depends(get_db)

):

    return db.query(Seating).all()


# =========================
# DELETE SEATING
# =========================

@router.delete("/delete/{id}")
def delete_seating(

    id: int,

    db: Session = Depends(get_db)

):

    seating = db.query(Seating).filter(
        Seating.id == id
    ).first()

    if seating:

        db.delete(seating)

        db.commit()

        return {

            "message": "Seating Deleted Successfully"

        }

    return {

        "message": "Seating Not Found"

    }

