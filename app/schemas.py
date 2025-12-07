# app/schemas.py
from datetime import datetime
from decimal import Decimal
from pydantic import BaseModel, Field, validator


class AppointmentBase(BaseModel):
    title: str = Field(..., min_length=3, max_length=255)
    category: str = Field(..., min_length=2, max_length=50)
    start_time: datetime
    end_time: datetime
    price: Decimal = Field(..., gt=0)

    @validator("end_time")
    def end_must_be_after_start(cls, v, values):
        start = values.get("start_time")
        if start and v <= start:
            raise ValueError("end_time must be after start_time")
        return v


class AppointmentCreate(AppointmentBase):
    pass


class Appointment(AppointmentBase):
    id: int
    is_sold: bool
    created_at: datetime

    class Config:
        orm_mode = True
