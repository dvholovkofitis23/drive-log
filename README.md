# DriveLog

![CI](https://github.com/dvholovkofitis23/drive-log/actions/workflows/ci.yml/badge.svg)

Вебзастосунок для обліку витрат на автомобіль та техобслуговування (наскрізний проєкт з дисципліни «Інженерія програмного забезпечення», ЧДТУ).

## Стек

Python 3, FastAPI, SQLAlchemy, SQLite, pytest, GitHub Actions.

## Структура

- `src/` – backend (FastAPI), опис запуску в `src/README.md`;
- `tests/` – unit- та API-тести (pytest);
- `.github/workflows/ci.yml` – CI: автоматичний запуск тестів;
- `docs/` – тест-план, звіт метрик якості, [Project Portfolio](docs/PROJECT_PORTFOLIO.md);
- `lab1`, `lab2`, `Lab3`, `Lab4`, `Lab5` – артефакти лабораторних робіт.

## Тести

```bash
pip install -r requirements.txt pytest-cov
pytest
```
