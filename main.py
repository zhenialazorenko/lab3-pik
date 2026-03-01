import sys
from PySide6.QtWidgets import (QApplication, QMainWindow, QTextEdit, 
                             QFileDialog, QDialog, QVBoxLayout, QLabel, QPushButton)
from PySide6.QtGui import QAction, QKeySequence
from PySide6.QtCore import Qt

# Клас для власного модального вікна замість QMessageBox
class CustomModal(QDialog):
    def __init__(self, title, message, parent=None):
        super().__init__(parent)
        self.setWindowTitle(title)
        self.setFixedSize(300, 150)
        self.setWindowModality(Qt.WindowModal)  # Робимо вікно модальним

        layout = QVBoxLayout()
        
        self.label = QLabel(message)
        self.label.setWordWrap(True)
        self.label.setAlignment(Qt.AlignCenter)
        
        self.close_button = QPushButton("Ок")
        self.close_button.clicked.connect(self.accept)
        # Стилізація кнопки під колір основного застосунку
        self.close_button.setStyleSheet("background-color: #4001E8; color: white; padding: 5px;")

        layout.addWidget(self.label)
        layout.addWidget(self.close_button)
        self.setLayout(layout)

class TextEditor(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Текстовий редактор Qt (PySide6)")
        self.resize(800, 600)

        self.text_edit = QTextEdit()
        self.setCentralWidget(self.text_edit)
        
        self.current_file = "" # Логіка зберігання як у вашому renderer.js

        # Стилізація QSS (аналог style.css)
        self.setStyleSheet("""
            QMainWindow { background-color: white; }
            QMenuBar { background-color: #4001E8; color: white; padding: 5px; }
            QMenuBar::item:selected { background-color: #5a1dfc; }
            QTextEdit { font-family: 'Times New Roman'; font-size: 20px; border: none; padding: 10px; }
        """)

        self.create_menu()

    def create_menu(self):
        # Виконання вимог Варіанту 2: меню Файл
        menubar = self.menuBar()
        file_menu = menubar.addMenu("Файл")

        # Новий (аналог btnNew)
        new_action = QAction("Новий", self)
        new_action.setShortcut(QKeySequence.New)
        new_action.triggered.connect(self.new_file)
        file_menu.addAction(new_action)

        # Відкрити (аналог btnOpen)
        open_action = QAction("Відкрити", self)
        open_action.setShortcut(QKeySequence.Open)
        open_action.triggered.connect(self.open_file)
        file_menu.addAction(open_action)

        # Зберегти (аналог btnSave)
        save_action = QAction("Зберегти", self)
        save_action.setShortcut(QKeySequence.Save)
        save_action.triggered.connect(self.save_file)
        file_menu.addAction(save_action)

        file_menu.addSeparator()

        # Вихід (аналог btnExit)
        exit_action = QAction("Вихід", self)
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)

    def show_error_modal(self, title, message):
        modal = CustomModal(title, message, self)
        modal.exec()

    def new_file(self):
        self.text_edit.clear()
        self.current_file = ""

    def open_file(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self, "Відкрити файл", "", "Text Files (*.txt);;All Files (*)"
        )
        if file_path:
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    self.text_edit.setText(f.read())
                self.current_file = file_path
            except Exception as e:
                self.show_error_modal("Помилка відкриття", f"Не вдалося відкрити: {e}")

    def save_file(self):
        # Логіка з renderer.js: якщо файл новий, питаємо куди зберегти
        if not self.current_file:
            file_path, _ = QFileDialog.getSaveFileName(
                self, "Зберегти файл", "", "Text Files (*.txt)"
            )
            if not file_path:
                return
            self.current_file = file_path

        try:
            with open(self.current_file, 'w', encoding='utf-8') as f:
                f.write(self.text_edit.toPlainText())
        except Exception as e:
            self.show_error_modal("Помилка збереження", f"Не вдалося зберегти: {e}")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    editor = TextEditor()
    editor.show()
    sys.exit(app.exec())