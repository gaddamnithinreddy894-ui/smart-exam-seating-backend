from sqlalchemy import Column, Integer, String
from app.core.database import Base


class StudentActivity(Base):

    __tablename__ = "student_activity"

    id = Column(Integer, primary_key=True, index=True)

    email = Column(String)

    date = Column(String)

    count = Column(Integer, default=1)