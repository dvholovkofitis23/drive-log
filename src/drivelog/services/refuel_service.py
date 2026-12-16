"""Бізнес-логіка додавання заправки (Sequence Diagram, ЛР №5)."""
from sqlalchemy import select
from sqlalchemy.orm import Session

from .. import models, schemas
from .consumption import calculate_consumption
from .validation import validate_refuel


def add_refuel(db: Session, vehicle_id: int, data: schemas.RefuelCreate):
    last = db.scalars(
        select(models.RefuelRecord)
        .where(models.RefuelRecord.vehicle_id == vehicle_id)
        .order_by(models.RefuelRecord.mileage.desc())
    ).first()
    prev_mileage = last.mileage if last else None

    validate_refuel(data, prev_mileage)

    record = models.RefuelRecord(vehicle_id=vehicle_id, **data.model_dump())
    db.add(record)
    db.commit()
    db.refresh(record)

    consumption = calculate_consumption(prev_mileage, data.mileage, data.liters)
    return record, consumption
