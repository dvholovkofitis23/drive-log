"""Перевірка даних заправки (BPMN: «Перевірити пробіг і суми»)."""
from collections.abc import Callable
from datetime import date

from .. import schemas


class ValidationError(Exception):
    """Дані заправки некоректні."""


# Правило: (умова порушення, повідомлення). Нове правило = новий елемент списку (OCP).
Rule = tuple[Callable[[schemas.RefuelCreate, int | None], bool], str]

RULES: list[Rule] = [
    (lambda d, prev: d.liters <= 0, "Кількість літрів має бути більшою за 0"),
    (lambda d, prev: d.total_cost < 0, "Сума не може бути від'ємною"),
    (lambda d, prev: d.date > date.today(), "Дата заправки не може бути в майбутньому"),
    (lambda d, prev: d.mileage < 0, "Пробіг не може бути від'ємним"),
    (
        lambda d, prev: prev is not None and d.mileage <= prev,
        "Пробіг має бути більшим за попередній",
    ),
]


def validate_refuel(data: schemas.RefuelCreate, prev_mileage: int | None) -> None:
    """Кидає ValidationError з повідомленням першого порушеного правила."""
    for is_violated, message in RULES:
        if is_violated(data, prev_mileage):
            raise ValidationError(message)
