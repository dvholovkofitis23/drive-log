def create_vehicle(client):
    r = client.post("/vehicles", json={"brand": "Skoda", "model": "Octavia", "year": 2015})
    assert r.status_code == 201
    return r.json()["id"]


def refuel(client, vid, mileage, liters=35, cost=1800, day="2026-12-01"):
    return client.post(
        f"/vehicles/{vid}/refuels",
        json={"date": day, "mileage": mileage, "liters": liters, "total_cost": cost},
    )


def test_first_refuel_has_no_consumption(client):
    vid = create_vehicle(client)
    r = refuel(client, vid, 1000)
    assert r.status_code == 201
    body = r.json()
    assert body["consumption_l_per_100km"] is None
    assert body["message"] == "недостатньо даних"


def test_second_refuel_calculates_consumption(client):
    vid = create_vehicle(client)
    refuel(client, vid, 1000)
    r = refuel(client, vid, 1500, liters=35)
    assert r.status_code == 201
    assert r.json()["consumption_l_per_100km"] == 7.0


def test_mileage_not_greater_than_previous_is_rejected(client):
    vid = create_vehicle(client)
    refuel(client, vid, 1000)
    r = refuel(client, vid, 900)
    assert r.status_code == 422
    assert "Пробіг" in r.json()["detail"]


def test_negative_liters_rejected(client):
    vid = create_vehicle(client)
    assert refuel(client, vid, 1000, liters=-1).status_code == 422


def test_unknown_vehicle_returns_404(client):
    r = refuel(client, 999, 1000)
    assert r.status_code == 404


def test_refuel_updates_vehicle_mileage(client):
    vid = create_vehicle(client)
    refuel(client, vid, 1500)
    assert client.get(f"/vehicles/{vid}").json()["current_mileage"] == 1500
