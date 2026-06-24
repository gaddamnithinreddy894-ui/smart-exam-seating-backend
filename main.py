
from fastapi import FastAPI

from app.routers import activity_router

from fastapi.middleware.cors import CORSMiddleware

from app.core.database import Base, engine

from app.routers import auth_router

from app.routers import student_router

from app.routers import room_router

from app.routers import schedule_router

from app.routers import hallticket_router

from app.routers.attendance_router import router as attendance_router
from app.routers.seating_router import router as seating_router

from app.routers import auth_router
from app.models.student_activity import StudentActivity

Base.metadata.create_all(bind=engine)


# =========================
# FASTAPI
# =========================

app = FastAPI()


# =========================
# DATABASE TABLES
# =========================

Base.metadata.create_all(bind=engine)


# =========================
# CORS
# =========================

app.add_middleware(

    CORSMiddleware,

    allow_origins=["*"],

    allow_credentials=True,

    allow_methods=["*"],

    allow_headers=["*"]

)


# =========================
# ROUTERS
# =========================

app.include_router(auth_router.router)

app.include_router(student_router.router)

app.include_router(room_router.router)

app.include_router(schedule_router.router)

app.include_router(hallticket_router.router)
app.include_router(activity_router.router)

app.include_router(auth_router.router)
app.include_router(attendance_router)
app.include_router(seating_router)




# =========================
# HOME
# =========================

@app.get("/")

def home():

    return {

        "message": "Exam Seating Backend Running Successfully"

    }

