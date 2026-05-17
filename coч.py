from PyQt5.QtWidgets import QApplication, QWidget, QHBoxLayout, QVBoxLayout, QListWidget, QTextEdit, QLabel
from PyQt5.QtGui import QPixmap
from PyQt5.QtCore import Qt
import json

# ---------- Создание JSON ----------
# countries = {
#     "Казахстан": {
#         "hello": "Сәлем Әлем",
#         "flag": "flags/kz.png"
#     },
#     "США": {
#         "hello": "Hello World",
#         "flag": "flags/usa.png"
#     },
#     "Россия": {
#         "hello": "Привет Мир",
#         "flag": "flags/ru.png"
#     }
# }
#
# with open('countries.json', 'w', encoding='utf-8') as file:
#     json.dump(countries, file, ensure_ascii=False)

app = QApplication([])
window = QWidget()
window.resize(1000, 700)
window.setWindowTitle('Привет Мир')
list_countries = QListWidget()
text_hello = QLabel()
text_hello.setAlignment(Qt.AlignCenter)
text_hello.setWordWrap(True)
image_label = QLabel('Тут будет флаг')
main_layout = QHBoxLayout()
left_layout = QVBoxLayout()
right_layout = QVBoxLayout()

left_layout.addWidget(list_countries)

right_layout.addWidget(image_label)
right_layout.addWidget(text_hello)

main_layout.addLayout(left_layout, 2)
main_layout.addLayout(right_layout, 5)

window.setLayout(main_layout)

window.setStyleSheet('''background-color: black;color: white;font-size: 24px;font-family: Verdana;border: 2px solid white;''')

with open('countries.json', 'r', encoding='utf-8') as file:
    countries = json.load(file)

for country in countries:
    list_countries.addItem(country)

def info_country():
    country = list_countries.currentItem().text()

    hello_text = countries[country]['hello']
    flag_path = countries[country]['flag']

    text_hello.setText(hello_text)

    pixmap = QPixmap(flag_path)

    image_label.setPixmap(pixmap.scaled(700,700,Qt.KeepAspectRatio))

list_countries.itemClicked.connect(info_country)

window.show()
app.exec()