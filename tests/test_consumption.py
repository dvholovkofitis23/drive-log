import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from drivelog.services.consumption import calculate_consumption


def test_consumption_basic():
    assert calculate_consumption(1000, 1500, 35) == 7.0


def test_consumption_no_previous_refuel():
    assert calculate_consumption(None, 1500, 35) is None


def test_consumption_zero_distance():
    assert calculate_consumption(1000, 1000, 35) is None
