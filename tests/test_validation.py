import os
import sys
from datetime import date

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from drivelog.schemas import RefuelCreate  # noqa: E402
from drivelog.services.validation import ValidationError, validate_refuel  # noqa: E402


def make(**kw):
    base = dict(date=date(2026, 12, 1), mileage=1500, liters=35, total_cost=1800)
    base.update(kw)
    return RefuelCreate(**base)


def test_valid_data_passes():
    validate_refuel(make(), prev_mileage=1000)


@pytest.mark.parametrize(
    "kw,prev",
    [
        ({"liters": 0}, 1000),
        ({"liters": -5}, 1000),
        ({"total_cost": -1}, 1000),
        ({"mileage": 1000}, 1000),
        ({"mileage": 900}, 1000),
        ({"date": date(2999, 1, 1)}, 1000),
    ],
)
def test_invalid_data_raises(kw, prev):
    with pytest.raises(ValidationError):
        validate_refuel(make(**kw), prev_mileage=prev)
