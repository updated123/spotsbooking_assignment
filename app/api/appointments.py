# app/api/appointments.py
from typing import List, Optional
from datetime import datetime

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from .. import schemas, crud
from ..database import get_db

router = APIRouter(prefix="/appointments", tags=["appointments"])


@router.post(
    "",
    response_model=schemas.Appointment,
    status_code=status.HTTP_201_CREATED,
)
def create_appointment(
    payload: schemas.AppointmentCreate,
    db: Session = Depends(get_db),
):
    # Basic business validation
    if payload.start_time <= datetime.utcnow():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="start_time must be in the future",
        )

    return crud.create_appointment(db, payload)


@router.get("", response_model=List[schemas.Appointment])
def list_appointments(
    category: Optional[str] = Query(None),
    start_from: Optional[datetime] = Query(None),
    start_to: Optional[datetime] = Query(None),
    min_price: Optional[float] = Query(None, ge=0),
    max_price: Optional[float] = Query(None, ge=0),
    limit: int = Query(50, ge=1, le=200),
    db: Session = Depends(get_db),
):
    if min_price is not None and max_price is not None and min_price > max_price:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="min_price cannot be greater than max_price",
        )

    items = crud.get_appointments(
        db=db,
        category=category,
        start_from=start_from,
        start_to=start_to,
        min_price=min_price,
        max_price=max_price,
        limit=limit,
    )
    return items
