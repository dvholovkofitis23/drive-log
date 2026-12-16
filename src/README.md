# DriveLog backend (prototype)

Backend на Python/FastAPI зі SQLite (стек з ЛР №1).

## Запуск

```bash
pip install -r requirements.txt
cd src
uvicorn drivelog.main:app --reload
```

Документація API: http://127.0.0.1:8000/docs

## Реалізовано

- `POST /vehicles` – додати автомобіль (спрощено, US-004).
- `POST /vehicles/{id}/refuels` – додати запис про заправку (US-005) і отримати витрату пального л/100 км (US-006).

Якщо попередньої заправки немає, у відповіді `consumption_l_per_100km = null` і `message = "недостатньо даних"`.
Некоректні дані (пробіг не більший за попередній, літри ≤ 0, від'ємна сума) повертають `422`.

## Тести

```bash
pytest
```
