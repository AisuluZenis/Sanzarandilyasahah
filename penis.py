import json
from pathlib import Path

FILE_PATH = Path("notes.json")


class NoteError(Exception):
    pass


class NoteAlreadyExists(NoteError):
    pass


class NoteNotFound(NoteError):
    pass


class EmptyTitleError(NoteError):
    pass


class NotesManager:
    def __init__(self, file_path=FILE_PATH):
        self.file_path = file_path

    def load_notes(self):
        """Загрузка заметок."""
        if not self.file_path.exists():
            return {}

        try:
            with open(self.file_path, "r", encoding="utf-8") as file:
                return json.load(file)

        except json.JSONDecodeError:
            print("Файл повреждён. Создан пустой словарь.")
            return {}

    def save_notes(self, notes):
        """Сохранение заметок."""
        with open(self.file_path, "w", encoding="utf-8") as file:
            json.dump(notes, file, ensure_ascii=False, indent=4)

    def add_note(self, title, text):
        """Добавление заметки."""
        title = title.strip()

        if not title:
            raise EmptyTitleError("Название не может быть пустым.")

        notes = self.load_notes()

        if title in notes:
            raise NoteAlreadyExists("Такая заметка уже существует.")

        notes[title] = text
        self.save_notes(notes)

        print("Заметка успешно добавлена.")

    def update_note(self, title, text):
        """Редактирование заметки."""
        notes = self.load_notes()

        if title not in notes:
            raise NoteNotFound("Заметка не найдена.")

        notes[title] = text
        self.save_notes(notes)

        print("Заметка обновлена.")

    def delete_note(self, title):
        """Удаление заметки."""
        notes = self.load_notes()

        if title not in notes:
            raise NoteNotFound("Заметка не найдена.")

        del notes[title]
        self.save_notes(notes)

        print("Заметка удалена.")

    def get_note(self, title):
        """Получение одной заметки."""
        notes = self.load_notes()

        if title not in notes:
            raise NoteNotFound("Заметка не найдена.")

        return notes[title]

    def show_all_notes(self):
        """Показ всех заметок."""
        notes = self.load_notes()

        if not notes:
            print("Список заметок пуст.")
            return

        print("\nВсе заметки:\n")

        for index, (title, text) in enumerate(notes.items(), start=1):
            print(f"{index}. {title}")
            print(f"   {text}\n")


# =========================
# Пример использования
# =========================

manager = NotesManager()

try:
    manager.add_note("Python", "Изучить классы")
    manager.add_note("Покупки", "Купить хлеб")
    manager.show_all_notes()

    manager.update_note("Python", "Изучить ООП полностью")

    print("Текст заметки:")
    print(manager.get_note("Python"))

    manager.delete_note("Покупки")

except NoteError as error:
    print(f"Ошибка: {error}")