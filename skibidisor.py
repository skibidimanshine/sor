from PyQt5.QtWidgets import *
import json
import os

FILE_NAME = "movies.json"

if not os.path.exists(FILE_NAME):
    movies = {
        "Интерстеллар": "Фантастика про космос, время и семью.",
        "1+1": "Добрый фильм про дружбу и поддержку."
    }
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(movies, file, ensure_ascii=False, indent=4)

app = QApplication([])

window = QWidget()
window.setWindowTitle("Моя коллекция фильмов")
window.resize(850, 600)

movie_list = QListWidget()
movie_review = QTextEdit()
movie_name = QLineEdit()
movie_name.setPlaceholderText("Введите название фильма...")

add_btn = QPushButton("Добавить фильм")
delete_btn = QPushButton("Удалить фильм")
save_btn = QPushButton("Сохранить отзыв")

main_layout = QHBoxLayout()
left_layout = QVBoxLayout()
right_layout = QVBoxLayout()
buttons_layout = QHBoxLayout()

left_layout.addWidget(QLabel("Фильмы"))
left_layout.addWidget(movie_list)

right_layout.addWidget(QLabel("Описание / отзыв"))
right_layout.addWidget(movie_review)
right_layout.addWidget(movie_name)

buttons_layout.addWidget(add_btn)
buttons_layout.addWidget(delete_btn)
buttons_layout.addWidget(save_btn)

right_layout.addLayout(buttons_layout)

main_layout.addLayout(left_layout, 3)
main_layout.addLayout(right_layout, 7)

window.setLayout(main_layout)


def load_movies():
    with open(FILE_NAME, "r", encoding="utf-8") as file:
        return json.load(file)


def save_movies(movies):
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(movies, file, ensure_ascii=False, indent=4)


def update_list():
    movie_list.clear()
    movies = load_movies()

    for movie in movies:
        movie_list.addItem(movie)


def add_movie():
    name = movie_name.text().strip()

    if name == "":
        return

    movies = load_movies()
    movies[name] = ""

    save_movies(movies)
    movie_name.clear()
    update_list()


def delete_movie():
    item = movie_list.currentItem()

    if item is None:
        return

    name = item.text()
    movies = load_movies()

    if name in movies:
        del movies[name]

    save_movies(movies)
    movie_review.clear()
    update_list()


def save_review():
    item = movie_list.currentItem()

    if item is None:
        return

    name = item.text()
    movies = load_movies()

    movies[name] = movie_review.toPlainText()

    save_movies(movies)


def show_review():
    item = movie_list.currentItem()

    if item is None:
        return

    name = item.text()
    movies = load_movies()

    movie_review.setText(movies[name])


add_btn.clicked.connect(add_movie)
delete_btn.clicked.connect(delete_movie)
save_btn.clicked.connect(save_review)
movie_list.itemClicked.connect(show_review)

update_list()

window.show()
app.exec()