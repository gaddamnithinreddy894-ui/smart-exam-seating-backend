
from sqlalchemy import Column, Integer, String, ForeignKey

from app.core.database import Base


class Seating(Base):

    __tablename__ = "seatings"


    id = Column(Integer, primary_key=True, index=True)

    room_no = Column(String)

    seat_no = Column(Integer)

    hall_ticket = Column(String)

    branch = Column(String)

