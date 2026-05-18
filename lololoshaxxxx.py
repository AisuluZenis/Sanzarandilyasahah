import sys

from PyQt5.QtWidgets import (
    QApplication,
    QWidget,
    QHBoxLayout,
    QVBoxLayout,
    QListWidget,
    QTextEdit,
    QPushButton,
    QInputDialog,
    QMessageBox,
    QLabel
)

from note_manager import NotesManager, NoteError


class NotesApp(QWidget):
    def __init__(self):
        super().__init__()

        self.manager = NotesManager()

        self.init_ui()
        self.load_notes()

    def init_ui(self):
        self.setWindowTitle("Умные заметки")
        self.resize(800, 500)

        # =========================
        # Главный layout
        # =========================
        main_layout = QHBoxLayout()

        # =========================
        # Левая панель
        # =========================
        left_layout = QVBoxLayout()

        self.notes_label = QLabel("Список заметок")

        self.notes_list = QListWidget()
        self.notes_list.itemClicked.connect(self.show_note)

        self.create_button = QPushButton("Создать")
        self.delete_button = QPushButton("Удалить")

        self.create_button.clicked.connect(self.create_note)
        self.delete_button.clicked.connect(self.delete_note)

        left_layout.addWidget(self.notes_label)
        left_layout.addWidget(self.notes_list)
        left_layout.addWidget(self.create_button)
        left_layout.addWidget(self.delete_button)

        # =========================
        # Правая панель
        # =========================
        right_layout = QVBoxLayout()

        self.editor = QTextEdit()
        self.editor.setPlaceholderText(
            "Выберите заметку или создайте новую..."
        )

        self.save_button = QPushButton("Сохранить")
        self.save_button.clicked.connect(self.save_note)

        right_layout.addWidget(self.editor)
        right_layout.addWidget(self.save_button)

        # =========================
        # Добавляем панели
        # =========================
        main_layout.addLayout(left_layout, 1)
        main_layout.addLayout(right_layout, 2)

        self.setLayout(main_layout)

    def load_notes(self):
        """Загрузка заметок в список."""
        self.notes_list.clear()

        notes = self.manager.load_notes()

        for title in notes.keys():
            self.notes_list.addItem(title)

        self.editor.clear()

    def show_note(self, item):
        """Показ текста заметки."""
        title = item.text()

        try:
            text = self.manager.get_note(title)
            self.editor.setText(text)

        except NoteError as error:
            self.show_error(str(error))

    def create_note(self):
        """Создание новой заметки."""
        title, ok = QInputDialog.getText(
            self,
            "Создание заметки",
            "Введите название:"
        )

        if not ok:
            return

        title = title.strip()

        if not title:
            self.show_error("Название не может быть пустым.")
            return

        try:
            self.manager.add_note(title, "")

            self.load_notes()

            # Автовыбор новой заметки
            for i in range(self.notes_list.count()):
                item = self.notes_list.item(i)

                if item.text() == title:
                    self.notes_list.setCurrentItem(item)
                    self.editor.clear()
                    break

            self.show_info("Заметка успешно создана.")

        except NoteError as error:
            self.show_error(str(error))

    def save_note(self):
        """Сохранение заметки."""
        current_item = self.notes_list.currentItem()

        if not current_item:
            self.show_error("Сначала выберите заметку.")
            return

        title = current_item.text()
        text = self.editor.toPlainText()

        try:
            self.manager.update_note(title, text)
            self.show_info("Заметка сохранена.")

        except NoteError as error:
            self.show_error(str(error))

    def delete_note(self):
        """Удаление заметки."""
        current_item = self.notes_list.currentItem()

        if not current_item:
            self.show_error("Выберите заметку для удаления.")
            return

        title = current_item.text()

        reply = QMessageBox.question(
            self,
            "Удаление",
            f"Удалить заметку '{title}'?",
            QMessageBox.Yes | QMessageBox.No
        )

        if reply == QMessageBox.Yes:
            try:
                self.manager.delete_note(title)

                self.load_notes()

                self.show_info("Заметка удалена.")

            except NoteError as error:
                self.show_error(str(error))

    def show_error(self, message):
        """Окно ошибки."""
        QMessageBox.warning(self, "Ошибка", message)

    def show_info(self, message):
        """Информационное окно."""
        QMessageBox.information(self, "Информация", message)


if __name__ == "__main__":
    app = QApplication(sys.argv)

    window = NotesApp()
    window.show()

    sys.exit(app.exec_())