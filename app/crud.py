# app/crud.py
from typing import List, Optional
from datetime import datetime

from sqlalchemy.orm import Session
from sqlalchemy import and_

from . import models, schemas


def create_appointment(db: Session, data: schemas.AppointmentCreate) -> models.Appointment:
    db_obj = models.Appointment(
        title=data.title,
        category=data.category,
        start_time=data.start_time,
        end_time=data.end_time,
        price=data.price,
        is_sold=False,
    )
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj


def get_appointments(
    db: Session,
    category: Optional[str] = None,
    start_from: Optional[datetime] = None,
    start_to: Optional[datetime] = None,
    min_price: Optional[float] = None,
    max_price: Optional[float] = None,
    limit: int = 50,
) -> List[models.Appointment]:
    query = db.query(models.Appointment).filter(models.Appointment.is_sold == False)

    if category:
        query = query.filter(models.Appointment.category == category)

    if start_from:
        query = query.filter(models.Appointment.start_time >= start_from)

    if start_to:
        query = query.filter(models.Appointment.start_time <= start_to)

    if min_price is not None:
        query = query.filter(models.Appointment.price >= min_price)

    if max_price is not None:
        query = query.filter(models.Appointment.price <= max_price)

    query = query.order_by(models.Appointment.start_time.asc())
    return query.limit(limit).all()
