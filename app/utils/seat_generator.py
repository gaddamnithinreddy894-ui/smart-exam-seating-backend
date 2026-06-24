from sqlalchemy.orm import Session
from app.models.user import User


from app.models.seating import Seating


def generate_seating(
    db: Session
):

    students = db.query(User).filter(
        User.role == "student"
    ).all()

    room_number = 101

    seat_number = 1

    for student in students:

        seating = Seating(

            student_name=student.name,

            hall_name=f"Hall-{room_number}",

            seat_number=str(seat_number),

            subject_name="Semester Exam"
        )

        db.add(seating)

        seat_number += 1

        if seat_number > 30:

            seat_number = 1

            room_number += 1

    db.commit()

    return {
        "message": "Seating Generated Successfully"
    }