# DriveLog

Вебзастосунок для обліку витрат на автомобіль та техобслуговування (наскрізний проєкт з дисципліни «Інженерія програмного забезпечення», ЧДТУ).

## Стек

Python 3, FastAPI, SQLAlchemy, SQLite, pytest.

## Структура

- `src/` – backend (FastAPI), опис запуску в `src/README.md`;
- `tests/` – unit- та API-тести (pytest);
- `docs/` – тест-план, звіт метрик якості;
- `lab1`, `lab2`, `Lab3`, `Lab4`, `Lab5` – артефакти лабораторних робіт.

## Тести

```bash
pip install -r requirements.txt pytest-cov
pytest
```
