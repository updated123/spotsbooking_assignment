# app/main.py
from fastapi import FastAPI

from .database import Base, engine
from .api import appointments

# Create DB tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="SpotsBooking Appointment API",
    version="0.1.0",
    description="Simple appointment listing module for SpotsBooking assignment",
)

app.include_router(appointments.router)