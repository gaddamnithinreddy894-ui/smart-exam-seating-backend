from sqlalchemy import Column, Integer, String
from app.core.database import Base

class Student(Base):

    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String)
    hall_ticket = Column(String)
    branch = Column(String)
    year = Column(String)
    section = Column(String)

 # ADD THIS