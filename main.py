
from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from app.core.database import Base, engine

# Models
from app.models.result import Result
from app.models.student_result import StudentResult
from app.models.student_activity import StudentActivity

# Routers
from app.routers import (
    auth_router,
    student_router,
    room_router,
    schedule_router,
    hallticket_router,
    result_router,
    activity_router,
    student_result_router,
)

from app.routers.attendance_router import router as attendance_router
from app.routers.seating_router import router as seating_router


# Create FastAPI application
app = FastAPI(
    title="Smart Exam Seating System API",
    version="1.0.0"
)


# Database tables
Base.metadata.create_all(bind=engine)


# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


# Static uploads directory
# Static uploads directory for Vercel
UPLOADS_DIR = Path("/tmp/uploads")
UPLOADS_DIR.mkdir(parents=True, exist_ok=True)

app.mount(
    "/uploads",
    StaticFiles(directory=str(UPLOADS_DIR)),
    name="uploads"
)
app.mount(
    "/uploads",
    StaticFiles(directory=str(UPLOADS_DIR)),
    name="uploads"
)


# Register routers
app.include_router(auth_router.router)
app.include_router(student_router.router)
app.include_router(room_router.router)
app.include_router(schedule_router.router)
app.include_router(result_router.router)
app.include_router(hallticket_router.router)
app.include_router(activity_router.router)
app.include_router(attendance_router)
app.include_router(seating_router)
app.include_router(student_result_router.router)


# Home route
@app.get("/")
def home():
    return {
        "message": "Exam Seating Backend Running Successfully"
    }
