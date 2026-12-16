"""Розрахунок витрати пального (US-006)."""


def calculate_consumption(prev_mileage, mileage, liters):
    """Повертає витрату л/100 км або None, якщо даних недостатньо."""
    if prev_mileage is None:
        return None
    distance = mileage - prev_mileage
    if distance <= 0:
        return None
    return round(liters / distance * 100, 2)
