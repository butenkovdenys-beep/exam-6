# Варіант 6 — Агент бібліотечного каталогу

## Завдання
Реалізувати систему обліку книг у бібліотеці та AI агента-бібліотекаря на базі Google ADK,
який шукає книги і журнали за назвою та надає інформацію про них українською мовою.

## OOP-завдання
1. Абстрактний клас `LibraryItem` з атрибутами `title`, `year: int` та абстрактним методом `get_info() -> dict`.
2. Класи `Book` та `Magazine`, що успадковують `LibraryItem` і реалізують `get_info()`:
   - `Book` додає поля `author` та `pages: int`;
   - `Magazine` додає поля `issue: int` та `topic`.
3. Клас `Library`, що:
   - зберігає елементи у приватному списку `__catalog` (інкапсуляція);
   - має методи `add(item)`, `find(title)` та `list_all()` (поліморфізм через `get_info()`).

### Демонстрація 4 парадигм ООП
- **Абстракція** — `LibraryItem(ABC)` з `@abstractmethod get_info()`.
- **Наслідування** — `Book` та `Magazine` успадковують `LibraryItem`.
- **Поліморфізм** — `Library.list_all()` викликає `get_info()` для будь-якого типу елемента.
- **Інкапсуляція** — приватний список `__catalog` у класі `Library`.

## AI-агент
- **Інструмент (tool):** `search_book(title: str) -> dict` — створює `Library`, наповнює її
  заздалегідь визначеними об'єктами `Book` і `Magazine`, викликає `find(title)`, отримує дані
  через `get_info()` і повертає їх. Якщо нічого не знайдено — повертає `{"found": False}`.
- **Промпт агента:** бібліотечний помічник, що шукає видання за назвою та описує їх
  українською мовою.

## Структура
```
exam_variant_6/
├── pyproject.toml
├── README.md
├── .gitignore
└── library_agent/
    ├── __init__.py
    ├── agent.py        # OOP-класи + tool search_book + root_agent
    └── .env.example
```

## Запуск
1. Встановити залежності:
   ```bash
   cd example/exam/oop_2/exam_variant_6
   poetry install
   ```
2. Налаштувати API ключ (отримати на https://aistudio.google.com/app/apikey):
   ```bash
   cp library_agent/.env.example library_agent/.env
   # відредагувати library_agent/.env та вставити реальний GOOGLE_API_KEY
   ```
3. Запустити агента:
   ```bash
   # CLI
   poetry run adk run library_agent
   # або веб-інтерфейс
   poetry run adk web --port 8000
   ```

## Приклади запитань до агента (демонстрація)
1. `Знайди книгу "Кобзар"` → автор Тарас Шевченко, 1840 рік, 304 сторінки.
2. `Що ти знаєш про журнал "Куншт"?` → випуск №12, тема "Наукова журналістика", 2023 рік.
3. `Знайди видання "Гаррі Поттер"` → не знайдено, агент пропонує уточнити назву.
