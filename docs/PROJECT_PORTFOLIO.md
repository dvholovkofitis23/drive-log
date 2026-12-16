# Project Portfolio: DriveLog

## Команда

| Учасник | Роль |
|---------|------|
| Денис Головко (КМ-2305, ЧДТУ) | Project Lead / Analyst / Developer (індивідуальний навчальний проєкт) |

Викладач: к.т.н., доцент Тетяна Миронюк.

## Репозиторій

- GitHub: https://github.com/dvholovkofitis23/drive-log
- CI Status: ![CI Badge](https://github.com/dvholovkofitis23/drive-log/actions/workflows/ci.yml/badge.svg)
- Дошка планування (GitHub Projects): https://github.com/users/dvholovkofitis23/projects/2

## Артефакти за лабораторними роботами

| ЛР | Тема | Документи / артефакти | Посилання |
|----|------|-----------------------|-----------|
| ЛР1 | Ідея та середовище | Бріф, Бачення, Специфікація v0.1, склад команди | [lab1/docs](https://github.com/dvholovkofitis23/drive-log/tree/main/lab1/docs) |
| ЛР2 | Вимоги (SRS) | SRS.docx, User Stories, GitHub Issues #1–#10 | [lab2/docs](https://github.com/dvholovkofitis23/drive-log/tree/main/lab2/docs), [Issues](https://github.com/dvholovkofitis23/drive-log/issues) |
| ЛР3 | Планування (Agile) | GitHub Projects (Kanban, Roadmap), Milestone Sprint 1 | [Lab3](https://github.com/dvholovkofitis23/drive-log/tree/main/Lab3), [Milestones](https://github.com/dvholovkofitis23/drive-log/milestones) |
| ЛР4 | BPMN | BPMN-діаграма процесу заправки (.bpmn, .png) | [Lab4/docs/diagrams](https://github.com/dvholovkofitis23/drive-log/tree/main/Lab4/docs/diagrams) |
| ЛР5 | Архітектура (UML) | Use Case, Class, Sequence (PlantUML) | [Lab5/Docs](https://github.com/dvholovkofitis23/drive-log/tree/main/Lab5/Docs) |
| ЛР6 | Розробка (Git) | Merged PR #12 (US-005, US-006), історія комітів | [PRs](https://github.com/dvholovkofitis23/drive-log/pulls?q=is%3Apr+is%3Aclosed), [commits](https://github.com/dvholovkofitis23/drive-log/commits/main) |
| ЛР7 | Метрики та рефакторинг | Звіт метрик, PR #13 (CC 7→3) | [docs/code-quality-report.md](https://github.com/dvholovkofitis23/drive-log/blob/main/docs/code-quality-report.md) |
| ЛР8 | Тестування | Тест-план, 44 тести, покриття 97 % | [docs/test_plan.docx](https://github.com/dvholovkofitis23/drive-log/blob/main/docs/test_plan.docx), [tests](https://github.com/dvholovkofitis23/drive-log/tree/main/tests) |
| ЛР9 | CI/CD | GitHub Actions workflow, badge, PR-перевірка (#14) | [.github/workflows](https://github.com/dvholovkofitis23/drive-log/tree/main/.github/workflows), [Actions](https://github.com/dvholovkofitis23/drive-log/actions) |

## Ключові рішення проєкту

- Стек Python/FastAPI + SQLite (ЛР1): швидкий прототип, мінімум інфраструктури.
- Шарова архітектура (ЛР5, ЛР7): роутери → сервіси → ORM-моделі; пошук автомобіля винесено в `vehicle_service` (DRY, SRP).
- Правила валідації винесено в таблицю `RULES` (ЛР7): нове правило додається без зміни функції (OCP), CC validate_refuel 7 → 3.
- Тести ізольовані від зовнішніх залежностей: in-memory SQLite з fixture (ЛР8); покриття 97 %.
- CI (ЛР9): кожен push у main/develop та PR до main запускає pytest у GitHub Actions; звіти покриття зберігаються як artifact.

## Використання ШІ у проєкті

- ЛР1: ChatGPT для генерації та первинного оцінювання ідей; Student Developer Pack (Copilot).
- ЛР2: див. розділ про ШІ у звіті до ЛР2.
- ЛР3: ChatGPT для первинної пріоритизації MoSCoW.
- ЛР4: ChatGPT для перевірки типів елементів BPMN за текстовим описом.
- ЛР5: ChatGPT для первинної генерації PlantUML-коду з ручним виправленням неточностей.
- ЛР6–ЛР9: Claude – ШІ-review коду, рефакторинг, генерація тестів і CI workflow; усі результати перевірялись (мутаційна перевірка тестів, запуск pipeline).
- GitHub Copilot як рев'юер PR на акаунті недоступний, тому ШІ-review виконував Claude.
