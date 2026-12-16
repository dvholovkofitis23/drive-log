"""Pydantic-схеми запитів і відповідей."""
from datetime import date

from pydantic import BaseModel, ConfigDict


class VehicleCreate(BaseModel):
    brand: str
    model: str
    year: int
    current_mileage: int = 0


class VehicleOut(VehicleCreate):
    model_config = ConfigDict(from_attributes=True)
    id: int


class RefuelCreate(BaseModel):
    date: date
    mileage: int
    liters: float
    total_cost: float
    full_tank: bool = True


class RefuelOut(RefuelCreate):
    model_config = ConfigDict(from_attributes=True)
    id: int
    vehicle_id: int


class RefuelResult(BaseModel):
    """Відповідь на додавання заправки: запис і розрахована витрата."""
    refuel: RefuelOut
    consumption_l_per_100km: float | None
    message: str | None = None
