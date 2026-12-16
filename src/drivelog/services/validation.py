"""Перевірка даних заправки (BPMN: «Перевірити пробіг і суми»)."""
from datetime import date

from .. import schemas


class ValidationError(Exception):
    """Дані заправки некоректні."""


def validate_refuel(data: schemas.RefuelCreate, prev_mileage: int | None) -> None:
    if data.liters <= 0:
        raise ValidationError("Кількість літрів має бути більшою за 0")
    if data.total_cost < 0:
        raise ValidationError("Сума не може бути від'ємною")
    if data.date > date.today():
        raise ValidationError("Дата заправки не може бути в майбутньому")
    if data.mileage < 0:
        raise ValidationError("Пробіг не може бути від'ємним")
    if prev_mileage is not None and data.mileage <= prev_mileage:
        raise ValidationError("Пробіг має бути більшим за попередній")
