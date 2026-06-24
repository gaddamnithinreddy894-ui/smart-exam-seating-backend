
from fastapi import APIRouter, Depends

from sqlalchemy.orm import Session

from pydantic import BaseModel

from app.core.database import get_db

from app.models.hallticket import HallTicket


router = APIRouter(

    prefix="/hallticket",

    tags=["HallTicket"]

)


# =========================
# Pydantic Model
# =========================

class HallTicketData(BaseModel):

    student_name: str

    hall_ticket: str

    email: str

    branch: str

    photo: str | None = None


# =========================
# ADD HALL TICKET
# =========================

@router.post("/add")

def add_hallticket(

    data: HallTicketData,

    db: Session = Depends(get_db)

):

    new_hallticket = HallTicket(

        student_name=data.student_name,

        hall_ticket=data.hall_ticket,

        email=data.email,

        branch=data.branch,

        photo=data.photo

    )

    db.add(new_hallticket)

    db.commit()

    db.refresh(new_hallticket)

    return {

        "message": "Hall Ticket Saved Successfully"

    }


# =========================
# GET ALL HALL TICKETS
# =========================

@router.get("/")

def get_halltickets(

    db: Session = Depends(get_db)

):

    halltickets = db.query(HallTicket).all()

    return halltickets


# =========================
# DELETE HALL TICKET
# =========================

@router.delete("/{id}")

def delete_hallticket(

    id: int,

    db: Session = Depends(get_db)

):

    hallticket = db.query(HallTicket).filter(

        HallTicket.id == id

    ).first()


    if hallticket:

        db.delete(hallticket)

        db.commit()

        return {

            "message": "Hall Ticket Deleted"

        }


    return {

        "message": "Hall Ticket Not Found"

    }

# =========================
# VERIFY HALL TICKET
# =========================

@router.get("/verify")

def verify_hallticket(

    hall_ticket: str,

    email: str,

    branch: str,

    db: Session = Depends(get_db)

):

    hallticket = db.query(HallTicket).filter(

        HallTicket.hall_ticket == hall_ticket,

        HallTicket.email == email,

        HallTicket.branch == branch

    ).first()


    if hallticket:

        return hallticket


    return {

        "message": "Invalid Details"

    }


