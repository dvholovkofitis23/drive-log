"""Бізнес-логіка додавання заправки (Sequence Diagram, ЛР №5)."""
from sqlalchemy import select
from sqlalchemy.orm import Session

from .. import models, schemas
from .consumption import calculate_consumption
from .validation import ValidationError, validate_refuel


class VehicleNotFound(Exception):
    """Автомобіль із таким id не існує."""


def _get_last_refuel(db: Session, vehicle_id: int) -> models.RefuelRecord | None:
    """Остання заправка автомобіля (за найбільшим пробігом)."""
    return db.scalars(
        select(models.RefuelRecord)
        .where(models.RefuelRecord.vehicle_id == vehicle_id)
        .order_by(models.RefuelRecord.mileage.desc())
    ).first()


def add_refuel(
    db: Session, vehicle_id: int, data: schemas.RefuelCreate
) -> tuple[models.RefuelRecord, float | None]:
    vehicle = db.get(models.Vehicle, vehicle_id)
    if vehicle is None:
        raise VehicleNotFound(f"Автомобіль {vehicle_id} не знайдено")

    last = _get_last_refuel(db, vehicle_id)
    prev_mileage = last.mileage if last else None
    prev_full_tank = last.full_tank if last else True

    validate_refuel(data, prev_mileage)

    record = models.RefuelRecord(vehicle_id=vehicle_id, **data.model_dump())
    db.add(record)
    vehicle.current_mileage = data.mileage
    db.commit()
    db.refresh(record)

    consumption = calculate_consumption(
        prev_mileage, data.mileage, data.liters, data.full_tank, prev_full_tank
    )
    return record, consumption
