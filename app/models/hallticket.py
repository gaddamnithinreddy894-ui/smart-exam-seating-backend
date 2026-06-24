
from sqlalchemy import Column, Integer, String

from app.core.database import Base


class HallTicket(Base):

    __tablename__ = "halltickets"


    id = Column(Integer, primary_key=True, index=True)

    student_name = Column(String)

    hall_ticket = Column(String)

    email = Column(String)

    branch = Column(String)

    photo = Column(String, nullable=True)

