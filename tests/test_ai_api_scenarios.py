"""Тести API, згенеровані ШІ (Claude) і перевірені вручну. Acceptance-сценарії US-005 / US-006."""
VEHICLE = {"brand": "Skoda", "model": "Octavia", "year": 2018}


def create_vehicle(client):
    return client.post("/vehicles", json=VEHICLE).json()["id"]


def refuel_payload(**overrides):
    data = {"date": "2026-12-01", "mileage": 1000, "liters": 40.0, "total_cost": 2000.0}
    data.update(overrides)
    return data


def test_should_return_201_and_saved_record_when_data_is_valid(client):
    # Arrange
    vehicle_id = create_vehicle(client)
    # Act
    response = client.post(f"/vehicles/{vehicle_id}/refuels", json=refuel_payload())
    # Assert
    assert response.status_code == 201
    body = response.json()
    assert body["refuel"]["mileage"] == 1000
    assert body["refuel"]["vehicle_id"] == vehicle_id


def test_should_return_no_data_message_when_it_is_the_first_refuel(client):
    # Arrange
    vehicle_id = create_vehicle(client)
    # Act
    body = client.post(f"/vehicles/{vehicle_id}/refuels", json=refuel_payload()).json()
    # Assert
    assert body["consumption_l_per_100km"] is None
    assert body["message"] == "недостатньо даних"


def test_should_return_7_l_per_100km_when_second_full_refuel_is_added(client):
    # Arrange
    vehicle_id = create_vehicle(client)
    client.post(f"/vehicles/{vehicle_id}/refuels", json=refuel_payload())
    # Act
    second = refuel_payload(date="2026-12-10", mileage=1500, liters=35.0)
    body = client.post(f"/vehicles/{vehicle_id}/refuels", json=second).json()
    # Assert
    assert body["consumption_l_per_100km"] == 7.0
    assert body["message"] is None


def test_should_not_calculate_consumption_when_previous_refuel_was_partial(client):
    # Arrange
    vehicle_id = create_vehicle(client)
    client.post(f"/vehicles/{vehicle_id}/refuels", json=refuel_payload(full_tank=False))
    # Act
    second = refuel_payload(date="2026-12-10", mileage=1500, liters=35.0)
    body = client.post(f"/vehicles/{vehicle_id}/refuels", json=second).json()
    # Assert
    assert body["consumption_l_per_100km"] is None


def test_should_return_422_when_required_field_is_missing(client):
    # Arrange
    vehicle_id = create_vehicle(client)
    payload = refuel_payload()
    del payload["liters"]
    # Act
    response = client.post(f"/vehicles/{vehicle_id}/refuels", json=payload)
    # Assert
    assert response.status_code == 422


def test_should_return_422_when_refuel_date_is_in_the_future(client):
    # Arrange
    vehicle_id = create_vehicle(client)
    # Act
    response = client.post(
        f"/vehicles/{vehicle_id}/refuels", json=refuel_payload(date="2999-01-01")
    )
    # Assert
    assert response.status_code == 422


def test_should_return_404_when_vehicle_does_not_exist(client):
    # Act
    response = client.get("/vehicles/999")
    # Assert
    assert response.status_code == 404


def test_should_update_vehicle_mileage_when_refuel_is_saved(client):
    # Arrange
    vehicle_id = create_vehicle(client)
    # Act
    client.post(f"/vehicles/{vehicle_id}/refuels", json=refuel_payload(mileage=1234))
    vehicle = client.get(f"/vehicles/{vehicle_id}").json()
    # Assert
    assert vehicle["current_mileage"] == 1234
