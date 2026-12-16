"""Unit-тести validate_refuel (US-005). Патерн AAA, назви should_[result]_when_[condition]."""
from datetime import date, timedelta

import pytest

from drivelog.schemas import RefuelCreate
from drivelog.services.validation import ValidationError, validate_refuel


def make_refuel(**overrides):
    data = dict(date=date(2026, 12, 1), mileage=1500, liters=35.0, total_cost=1800.0)
    data.update(overrides)
    return RefuelCreate(**data)


def test_should_pass_when_all_data_is_valid():
    # Arrange
    refuel = make_refuel()
    # Act
    result = validate_refuel(refuel, prev_mileage=1000)
    # Assert
    assert result is None


def test_should_pass_when_there_is_no_previous_refuel():
    # Arrange
    refuel = make_refuel(mileage=10)
    # Act
    result = validate_refuel(refuel, prev_mileage=None)
    # Assert
    assert result is None


def test_should_pass_when_refuel_date_is_today():
    # Arrange
    refuel = make_refuel(date=date.today())
    # Act
    result = validate_refuel(refuel, prev_mileage=1000)
    # Assert
    assert result is None


def test_should_raise_when_mileage_equals_previous_mileage():
    # Arrange
    refuel = make_refuel(mileage=1000)
    # Act & Assert
    with pytest.raises(ValidationError, match="більшим за попередній"):
        validate_refuel(refuel, prev_mileage=1000)


def test_should_raise_when_liters_is_zero():
    # Arrange
    refuel = make_refuel(liters=0)
    # Act & Assert
    with pytest.raises(ValidationError, match="літрів"):
        validate_refuel(refuel, prev_mileage=1000)


def test_should_raise_when_refuel_date_is_tomorrow():
    # Arrange
    refuel = make_refuel(date=date.today() + timedelta(days=1))
    # Act & Assert
    with pytest.raises(ValidationError, match="майбутньому"):
        validate_refuel(refuel, prev_mileage=1000)


def test_should_report_first_violated_rule_when_several_rules_are_broken():
    # Arrange: некоректні і літри, і сума
    refuel = make_refuel(liters=-1, total_cost=-5)
    # Act & Assert
    with pytest.raises(ValidationError, match="літрів"):
        validate_refuel(refuel, prev_mileage=None)


def test_should_raise_when_total_cost_is_slightly_negative():
    # Arrange: межове значення одразу нижче нуля
    refuel = make_refuel(total_cost=-0.01)
    # Act & Assert
    with pytest.raises(ValidationError, match="Сума"):
        validate_refuel(refuel, prev_mileage=1000)
