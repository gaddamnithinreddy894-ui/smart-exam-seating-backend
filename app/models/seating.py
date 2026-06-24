from sqlalchemy import Column, Integer, String

from app.core.database import Base


class Seating(Base):

    __tablename__ = "seating"

    id = Column(Integer, primary_key=True, index=True)

    hall_ticket = Column(String)

    room_name = Column(String)

    seat_number = Column(String)

    branch = Column(String)