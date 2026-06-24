from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.room import Room

router = APIRouter(
    prefix="/rooms",
    tags=["Rooms"]
)


# =========================
# ADD ROOM
# =========================

@router.post("/add")
def add_room(

    room_no: str,
    block: str,
    capacity: int,
    
    db: Session = Depends(get_db)

):

    new_room = Room(

        room_no=room_no,
        block=block,
        capacity=capacity,
        status="Active"
    )

    db.add(new_room)

    db.commit()

    db.refresh(new_room)

    return {

        "message": "Room Added Successfully"
    }


# =========================
# GET ROOMS
# =========================

@router.get("/")
def get_rooms(

    db: Session = Depends(get_db)

):

    rooms = db.query(Room).all()

    return rooms

# DELETE ROOM

@router.delete("/delete/{id}")
def delete_room(

    id: int,
    db: Session = Depends(get_db)

):

    room = db.query(Room).filter(

        Room.id == id

    ).first()

    if not room:

        return {

            "message": "Room Not Found"
        }

    db.delete(room)

    db.commit()

    return {

        "message": "Room Deleted Successfully"
    }

