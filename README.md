<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python"/>
  <img src="https://img.shields.io/badge/PySide6-Qt%206-41CD52?style=for-the-badge&logo=qt&logoColor=white" alt="PySide6"/>
  <img src="https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey?style=for-the-badge" alt="Platform"/>
</p>

# ✏️ Текстовий редактор Qt (PySide6)

> **Лабораторна робота №3**
>
> Десктопний текстовий редактор, побудований на Python + PySide6 (Qt 6).
> Варіант 2 — меню «Файл» з операціями створення, відкриття та збереження текстових документів.

---

## 🚀 Можливості

| Функція | Опис |
|---|---|
| 📄 **Новий файл** | Створення порожнього документа (`Ctrl+N` / `⌘N`) |
| 📂 **Відкрити файл** | Відкриття `.txt` файлів через системний діалог (`Ctrl+O` / `⌘O`) |
| 💾 **Зберегти файл** | Збереження у поточний файл або «Зберегти як…» для нового (`Ctrl+S` / `⌘S`) |
| 🚪 **Вихід** | Коректне закриття застосунку |
| 🎨 **Стилізація** | Кастомна тема з фірмовим фіолетовим акцентом `#4001E8` |
| 🪟 **Модальні вікна** | Власний клас `CustomModal` замість стандартного `QMessageBox` |

---

## 📸 Структура проєкту

```
lab3-pik/
├── main.py            # Головний файл застосунку
├── Media/
│   ├── first.txt      # Тестовий файл 1
│   └── second.txt     # Тестовий файл 2
└── README.md          # Документація
```

---

## ⚙️ Встановлення та запуск

### 1. Клонування репозиторію

```bash
git clone <url-репозиторію>
cd lab3-pik
```

### 2. Створення віртуального середовища (рекомендовано)

```bash
python -m venv venv
source venv/bin/activate        # macOS / Linux
# venv\Scripts\activate         # Windows
```

### 3. Встановлення залежностей

```bash
pip install PySide6
```

### 4. Запуск

```bash
python main.py
```

---

## 🏗️ Архітектура

```
QApplication
 └── TextEditor (QMainWindow)
      ├── QMenuBar  ─── "Файл"
      │     ├── Новий    (QAction → new_file)
      │     ├── Відкрити (QAction → open_file)
      │     ├── Зберегти (QAction → save_file)
      │     └── Вихід    (QAction → close)
      ├── QTextEdit (центральний віджет)
      └── CustomModal (QDialog) ── обробка помилок
```

### Ключові класи

| Клас | Батьківський клас | Призначення |
|---|---|---|
| `TextEditor` | `QMainWindow` | Головне вікно редактора з меню та текстовим полем |
| `CustomModal` | `QDialog` | Кастомне модальне вікно для повідомлень про помилки |

---

## 🎨 Стилізація (QSS)

Застосунок використовує вбудовану QSS-стилізацію (аналог CSS для Qt):

- **Меню-бар** — фіолетовий фон `#4001E8` з білим текстом
- **Текстове поле** — шрифт *Times New Roman*, розмір 20px, без рамки
- **Кнопки модальних вікон** — фірмовий фіолетовий акцент

---

## 🛠️ Технології

- **Python 3.10+**
- **PySide6** — офіційні біндинги Qt 6 для Python
- **Qt 6** — крос-платформний UI-фреймворк

---

## 📝 Ліцензія

Цей проєкт створено в рамках навчальної лабораторної роботи.

---

<p align="center">
  Зроблено з 💜 на PySide6
</p>

