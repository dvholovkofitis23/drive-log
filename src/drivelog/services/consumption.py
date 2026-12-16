"""Розрахунок витрати пального (US-006)."""


def calculate_consumption(prev_mileage, mileage, liters, full_tank=True, prev_full_tank=True):
    """Повертає витрату л/100 км або None, якщо даних недостатньо.

    Метод «повного баку»: витрата рахується лише між двома заправками до
    повного баку, інакше результат був би занижено.
    """
    if prev_mileage is None or not full_tank or not prev_full_tank:
        return None
    distance = mileage - prev_mileage
    if distance <= 0:
        return None
    return round(liters / distance * 100, 2)
