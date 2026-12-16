# Фрагмент для README.md (розділ Architecture)

## Architecture

UML-діаграми архітектури (PlantUML, текст зберігається в `docs/diagrams/`):

- Use Case: [use_case.puml](docs/diagrams/use_case.puml), [use_case.png](docs/diagrams/use_case.png)
- Class: [class.puml](docs/diagrams/class.puml), [class.png](docs/diagrams/class.png)
- Sequence (додавання запису про заправку): [sequence_add_refuel.puml](docs/diagrams/sequence_add_refuel.puml), [sequence_add_refuel.png](docs/diagrams/sequence_add_refuel.png)

![Use Case](docs/diagrams/use_case.png)

---

# Фрагмент для SRS.docx (розділ «4. Моделі системи»)

4. Моделі системи

4.1 Use Case Diagram – варіанти використання DriveLog: 3 актори (Гість, Зареєстрований користувач, Адміністратор), 12 варіантів використання. Зображення: docs/diagrams/use_case.png.

4.2 Class Diagram – структура даних: User, Administrator, Vehicle, RefuelRecord, FuelConsumption, Expense, ServiceRecord, Reminder та перерахування Role, ExpenseCategory. Зображення: docs/diagrams/class.png.

4.3 Sequence Diagram – сценарій «Додавання запису про заправку» (FR заправки та розрахунку витрати; US-005, US-006). Зображення: docs/diagrams/sequence_add_refuel.png.

Commit: Add UML architecture diagrams: use case, class, sequence
