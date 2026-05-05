from PyQt5.QtWidgets import (
    QApplication, QWidget, QHBoxLayout, QVBoxLayout,
    QListWidget, QTextEdit, QLineEdit, QPushButton,
    QMessageBox
)
import json
import os

FILE_NAME = "countries_guide.json"


def load_countries():
    if not os.path.exists(FILE_NAME):
        return {}

    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            return json.load(file)
    except json.JSONDecodeError:
        return {}


def save_countries():
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(countries, file, ensure_ascii=False, indent=4)


def update_country_list():
    list_countries.clear()
    for country in sorted(countries):
        list_countries.addItem(country)


def get_selected_country():
    item = list_countries.currentItem()
    if item is None:
        QMessageBox.warning(window, "Ошибка", "Сначала выберите страну.")
        return None
    return item.text()


def add_country():
    country = name_countries.text().strip()

    if not country:
        QMessageBox.warning(window, "Ошибка", "Введите название страны.")
        return

    if country in countries:
        QMessageBox.warning(window, "Ошибка", "Такая страна уже есть.")
        return

    countries[country] = ""
    save_countries()

    name_countries.clear()
    update_country_list()


def delete_country():
    country = get_selected_country()
    if country is None:
        return

    del countries[country]
    save_countries()

    text_countries.clear()
    update_country_list()


def save_description():
    country = get_selected_country()
    if country is None:
        return

    countries[country] = text_countries.toPlainText()
    save_countries()

    QMessageBox.information(window, "Готово", "Описание сохранено.")


def show_country_info():
    country = get_selected_country()
    if country is None:
        return

    text_countries.setText(countries.get(country, ""))


app = QApplication([])

window = QWidget()
window.setWindowTitle("Путеводитель")
window.resize(1000, 800)

list_countries = QListWidget()
text_countries = QTextEdit()

name_countries = QLineEdit()
name_countries.setPlaceholderText("Введите название страны...")

add_country_button = QPushButton("Добавить страну")
del_country_button = QPushButton("Удалить страну")
edit_country_button = QPushButton("Сохранить описание")

main_layout = QHBoxLayout()
left_layout = QVBoxLayout()
right_layout = QVBoxLayout()
buttons_layout = QHBoxLayout()

buttons_layout.addWidget(add_country_button)
buttons_layout.addWidget(del_country_button)
buttons_layout.addWidget(edit_country_button)

left_layout.addWidget(list_countries)

right_layout.addWidget(text_countries)
right_layout.addWidget(name_countries)
right_layout.addLayout(buttons_layout)

main_layout.addLayout(left_layout, 2)
main_layout.addLayout(right_layout, 8)

window.setLayout(main_layout)

countries = load_countries()
update_country_list()

add_country_button.clicked.connect(add_country)
del_country_button.clicked.connect(delete_country)
edit_country_button.clicked.connect(save_description)
list_countries.itemClicked.connect(show_country_info)

window.show()
app.exec()