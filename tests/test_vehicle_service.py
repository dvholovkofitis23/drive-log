import pytest

from drivelog import schemas
from drivelog.services import vehicle_service
from drivelog.services.vehicle_service import VehicleNotFound


def test_create_and_get_vehicle(db):
    # Arrange
    data = schemas.VehicleCreate(brand="Skoda", model="Octavia", year=2018)
    # Act
    created = vehicle_service.create_vehicle(db, data)
    found = vehicle_service.get_vehicle(db, created.id)
    # Assert
    assert found.brand == "Skoda"
    assert found.current_mileage == 0


def test_get_vehicle_raises_when_missing(db):
    with pytest.raises(VehicleNotFound):
        vehicle_service.get_vehicle(db, 999)
