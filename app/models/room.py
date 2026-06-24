from sqlalchemy import Column, Integer, String

from app.core.database import Base


class Room(Base):

    __tablename__ = "rooms"

    id = Column(Integer, primary_key=True, index=True)

    room_no = Column(String)

    block = Column(String)

    capacity = Column(Integer)

    status = Column(String)