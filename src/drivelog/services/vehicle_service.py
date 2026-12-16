"""Операції з автомобілями (єдине місце доступу до моделі Vehicle)."""
from sqlalchemy.orm import Session

from .. import models, schemas


class VehicleNotFound(Exception):
    """Автомобіль із таким id не існує."""


def create_vehicle(db: Session, data: schemas.VehicleCreate) -> models.Vehicle:
    vehicle = models.Vehicle(**data.model_dump())
    db.add(vehicle)
    db.commit()
    db.refresh(vehicle)
    return vehicle


def get_vehicle(db: Session, vehicle_id: int) -> models.Vehicle:
    vehicle = db.get(models.Vehicle, vehicle_id)
    if vehicle is None:
        raise VehicleNotFound(f"Автомобіль {vehicle_id} не знайдено")
    return vehicle
