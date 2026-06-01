"""Варіант 6 — Агент бібліотечного каталогу.

Реалізує систему обліку книг у бібліотеці та демонструє усі 4 парадигми ООП:
- Абстракція: абстрактний клас `LibraryItem` з абстрактним методом `get_info()`.
- Наслідування: `Book` та `Magazine` успадковують `LibraryItem`.
- Поліморфізм: `Library.list_all()` викликає `get_info()` для різних типів елементів.
- Інкапсуляція: приватний список `__catalog` у класі `Library`.
"""

from abc import ABC, abstractmethod

from google.adk.agents import Agent

MODEL = "gemini-2.5-flash"


# --- Абстракція ---
class LibraryItem(ABC):
    """Абстрактний елемент бібліотечного каталогу."""

    def __init__(self, title: str, year: int):
        self.title = title
        self.year = year

    @abstractmethod
    def get_info(self) -> dict:
        """Повертає словник з інформацією про елемент."""
        raise NotImplementedError


# --- Наслідування + Поліморфізм ---
class Book(LibraryItem):
    """Книга з автором та кількістю сторінок."""

    def __init__(self, title: str, year: int, author: str, pages: int):
        super().__init__(title, year)
        self.author = author
        self.pages = pages

    def get_info(self) -> dict:
        return {
            "found": True,
            "type": "Книга",
            "title": self.title,
            "year": self.year,
            "author": self.author,
            "pages": self.pages,
        }


class Magazine(LibraryItem):
    """Журнал з номером випуску та тематикою."""

    def __init__(self, title: str, year: int, issue: int, topic: str):
        super().__init__(title, year)
        self.issue = issue
        self.topic = topic

    def get_info(self) -> dict:
        return {
            "found": True,
            "type": "Журнал",
            "title": self.title,
            "year": self.year,
            "issue": self.issue,
            "topic": self.topic,
        }


# --- Інкапсуляція ---
class Library:
    """Бібліотека, що зберігає каталог елементів у приватному списку."""

    def __init__(self):
        self.__catalog: list[LibraryItem] = []

    def add(self, item: LibraryItem) -> None:
        self.__catalog.append(item)

    def find(self, title: str) -> LibraryItem | None:
        for item in self.__catalog:
            if item.title.lower() == title.lower():
                return item
        return None

    def list_all(self) -> list[dict]:
        # Поліморфізм: get_info() викликається незалежно від типу елемента.
        return [item.get_info() for item in self.__catalog]


def _build_catalog() -> Library:
    """Створює бібліотеку та наповнює її заздалегідь визначеними виданнями."""
    library = Library()
    library.add(Book("Кобзар", 1840, "Тарас Шевченко", 304))
    library.add(Book("Тіні забутих предків", 1911, "Михайло Коцюбинський", 96))
    library.add(Book("Місто", 1928, "Валер'ян Підмогильний", 480))
    library.add(Magazine("Наука і життя", 2024, 7, "Популярна наука"))
    library.add(Magazine("Куншт", 2023, 12, "Наукова журналістика"))
    return library


# --- Інструмент (tool) для AI агента ---
def search_book(title: str) -> dict:
    """Шукає видання (книгу або журнал) за назвою у бібліотечному каталозі.

    Args:
        title: Назва видання, яке потрібно знайти.

    Returns:
        Словник з інформацією про видання, або {"found": False}, якщо не знайдено.
    """
    library = _build_catalog()
    item = library.find(title)
    if item is None:
        return {"found": False, "title": title}
    return item.get_info()


root_agent = Agent(
    name="library_catalog_agent",
    model=MODEL,
    description="Бібліотечний помічник, що шукає книги та журнали за назвою.",
    instruction="""
    Ти бібліотечний помічник каталогу.
    Твоє завдання — шукати книги та журнали за назвою за допомогою
    інструмента `search_book` та надавати користувачу інформацію про них.

    Правила:
    - Завжди відповідай українською мовою.
    - Щоб знайти видання, використовуй інструмент `search_book`, передаючи назву.
    - Якщо видання знайдено (`found` = true), коротко й зрозуміло опиши його:
      для книги вкажи тип, назву, автора, рік та кількість сторінок;
      для журналу — тип, назву, номер випуску, тему та рік.
    - Якщо видання не знайдено (`found` = false), ввічливо повідом про це
      та запропонуй уточнити назву.
    - Будь доброзичливим та лаконічним.
    """,
    tools=[search_book],
)
