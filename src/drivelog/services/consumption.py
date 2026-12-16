"""Розрахунок витрати пального (US-006)."""

KM_BASE = 100  # витрата рахується на 100 км
PRECISION = 2  # знаків після коми у результаті


def _has_enough_data(prev_mileage: int | None, full_tank: bool, prev_full_tank: bool) -> bool:
    """Метод «повного баку»: потрібна попередня заправка і обидві до повного баку."""
    return prev_mileage is not None and full_tank and prev_full_tank


def calculate_consumption(prev_mileage, mileage, liters, full_tank=True, prev_full_tank=True):
    """Повертає витрату л/100 км або None, якщо даних недостатньо."""
    if not _has_enough_data(prev_mileage, full_tank, prev_full_tank):
        return None
    distance = mileage - prev_mileage
    if distance <= 0:
        return None
    return round(liters / distance * KM_BASE, PRECISION)
