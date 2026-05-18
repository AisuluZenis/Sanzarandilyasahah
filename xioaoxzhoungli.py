from note_manager import NotesManager, NoteError

manager = NotesManager()


def show_menu():
    print("\n========== МЕНЮ ==========")
    print("1. Показать заметки")
    print("2. Создать заметку")
    print("3. Изменить заметку")
    print("4. Удалить заметку")
    print("5. Найти заметку")
    print("0. Выход")
    print("===========================")


def show_notes():
    notes = manager.load_notes()

    if not notes:
        print("\nСписок заметок пуст.")
        return

    print("\nВаши заметки:\n")

    for index, (title, text) in enumerate(notes.items(), start=1):
        print(f"{index}. {title}")
        print(f"   {text}\n")


def create_note():
    title = input("Введите название: ").strip()
    text = input("Введите текст: ").strip()

    try:
        manager.add_note(title, text)

    except NoteError as error:
        print(f"Ошибка: {error}")


def edit_note():
    title = input("Введите название заметки: ").strip()

    try:
        old_text = manager.get_note(title)

        print(f"\nСтарый текст:\n{old_text}")

        new_text = input("\nВведите новый текст: ").strip()

        manager.update_note(title, new_text)

    except NoteError as error:
        print(f"Ошибка: {error}")


def remove_note():
    title = input("Введите название заметки: ").strip()

    try:
        manager.delete_note(title)

    except NoteError as error:
        print(f"Ошибка: {error}")


def find_note():
    title = input("Введите название заметки: ").strip()

    try:
        text = manager.get_note(title)

        print("\nНайдена заметка:")
        print(f"Название: {title}")
        print(f"Текст: {text}")

    except NoteError as error:
        print(f"Ошибка: {error}")


def main():
    while True:
        show_menu()

        choice = input("Выберите действие: ").strip()

        if choice == "1":
            show_notes()

        elif choice == "2":
            create_note()

        elif choice == "3":
            edit_note()

        elif choice == "4":
            remove_note()

        elif choice == "5":
            find_note()

        elif choice == "0":
            print("Программа завершена.")
            break

        else:
            print("Неверный выбор. Попробуйте снова.")


if __name__ == "__main__":
    main()