"""Unit-тести calculate_consumption (US-006). Патерн AAA."""
import pytest

from drivelog.services.consumption import calculate_consumption


def test_should_return_7_when_35_liters_were_used_per_500_km():
    # Arrange
    prev_mileage, mileage, liters = 1000, 1500, 35
    # Act
    result = calculate_consumption(prev_mileage, mileage, liters)
    # Assert
    assert result == 7.0


def test_should_round_to_two_decimals_when_result_is_fractional():
    # Arrange: 10 / 300 * 100 = 3.3333...
    prev_mileage, mileage, liters = 0, 300, 10
    # Act
    result = calculate_consumption(prev_mileage, mileage, liters)
    # Assert
    assert result == 3.33


def test_should_return_none_when_there_is_no_previous_refuel():
    # Arrange
    prev_mileage = None
    # Act
    result = calculate_consumption(prev_mileage, 1500, 35)
    # Assert
    assert result is None


def test_should_return_none_when_distance_is_zero():
    # Arrange
    prev_mileage = mileage = 1000
    # Act
    result = calculate_consumption(prev_mileage, mileage, 35)
    # Assert
    assert result is None


def test_should_return_none_when_distance_is_negative():
    # Arrange
    prev_mileage, mileage = 1500, 1000
    # Act
    result = calculate_consumption(prev_mileage, mileage, 35)
    # Assert
    assert result is None


@pytest.mark.parametrize(
    "full_tank, prev_full_tank",
    [(False, True), (True, False), (False, False)],
)
def test_should_return_none_when_any_refuel_is_not_full_tank(full_tank, prev_full_tank):
    # Arrange
    args = dict(full_tank=full_tank, prev_full_tank=prev_full_tank)
    # Act
    result = calculate_consumption(1000, 1100, 10, **args)
    # Assert
    assert result is None
