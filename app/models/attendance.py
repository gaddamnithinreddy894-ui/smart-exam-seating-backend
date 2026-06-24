
from sqlalchemy import Column, Integer, String, Float

from app.core.database import Base


class Attendance(Base):

    __tablename__ = "monthly_attendance"


    id = Column(Integer, primary_key=True, index=True)

    hall_ticket = Column(String)

    student_name = Column(String)

    branch = Column(String)

    year = Column(String)

    semester = Column(String)

    month = Column(String)

    total_classes = Column(Integer)

    attended_classes = Column(Integer)

    percentage = Column(Float)

