import os
import sys

from PySide6.QtCore import Qt, QPoint, QSize, Qt
from PySide6.QtGui import QAction, QPixmap, QImage, QBitmap, QIcon, QMovie
from PySide6.QtWidgets import QApplication, QWidget, QPushButton, QMainWindow, QLabel, QMenu, QSizePolicy, QToolButton

WINDOW_STANDARD_HEIGHT = 480
USER_DIR = os.environ.get("USERPROFILE")
EXAMPLE_PATH_FLD = os.path.join(USER_DIR, "Pictures")


# Так как я ещё начинающий кодер, надо перечислить несколько конвенций в моём коде:
# (Часть из них следует PEP 8, т. к. у меня ругается IDE(()
# 1.    # КОД
# 1.1.  Вокруг блоков кода нужно как минимум одну "\n" (частично из PEP 8)
# 1.2.  Вокруг функций и классов верхнего уровня нужно ровно 2 "\n" (согласно PEP 8)
#       (Этот коментарий считается функциональным)
# 2.    Нужно разделять различный функционал/манипуляцию с объектами ровно одной "\n"
# 3.    # КОМЕНТИРОВАНИЕ
# 3.1   Коментирование кода начинается от нужной ему табуляции (ЗАВИСИЩЕЙ ОТ ПРЕДЫДУЩЕГО КОДА)
#       (НЕНАВИЖУ PEP!!!)
# 3.2   Добавление коментария в строку с кодом должно быть после двух пробелов (согласно PEP 8)
# 3.3   Коментирование не в стоке кода должно быть оформлено согласно с пунктом 3.1
# 3.4   Словестный коментарий должен быть с минимум 1 экстра пробелом после "#"
# 4.    (ОПЦИОНАЛЬНО (а другим (не мне) обязательно)) Код должен быть ровненький и естетичненький :З


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.did_things = False

        self.central_not_main = QWidget()
        self.setCentralWidget(self.central_not_main)  # Много вещей ломаются, если нужно прикрепить чего нибуть на
        # главное окно, а не на прикреплённый виджет внутри. Из названия понятно, что оно занимается только окном.

        self.btn = QToolButton()  # Используем toolbutton для отображения кнопки с картинкой
        self.btn.setText("Testbtntext")

        self.test_photo = QPixmap(os.path.join(USER_DIR, "Pictures\\chill_gif.gif"))  # Пихмапа статична
        self.test_photo = self.test_photo.scaledToHeight(WINDOW_STANDARD_HEIGHT)
        #                                 ^^^^^^ Безполезно. Нужно начать использовать QSize

        #self.test_photo2 = QBitmap("C:\\Users\\Алька\\Pictures\\PHONE\\IMG_20261115_230506.jpg")
        #self.test_photo2 = self.test_photo2.scaledToHeight(WINDOW_STANDARD_HEIGHT)
        # Однобитное изображение

        self.test_movie = QMovie(os.path.join(USER_DIR, "Pictures\\chill_gif.gif"))  # Мувик динамично
        self.test_movie.setScaledSize(self.test_photo.size())  # Как делать размер нахфиг? Надо научиться наконец.
        self.test_movie.start()

        self.test_icon = QIcon(self.test_photo)
        self.btn.setIcon(self.test_icon)
        self.btn.setIconSize(self.test_photo.size())  # TODO: QSize идёт по мою душу
        self.btn.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextUnderIcon)

        self.label = QLabel()
        #self.label2 = QLabel()
        self.label.setMovie(self.test_movie)

        # Выставляю напоказ!
        self.label.show()
        self.btn.show()
        #self.label2.show()

        # Сигналы делают с помощью `connect`
        #self.button.clicked.connect(self.many_things)

    #def many_things(self):
    #        if self.did_things: return
    #        self.did_things = True


class FileGetter:
    def __init__(self, path: str):
        self.path = os.path.abspath(path)   # abspath достоверно делает так, что у нас абсолютный путь

        self.folderlist = []
        self.filelist = []
        self.from_folder = []

        with os.scandir(self.path) as self.folderfiles:  # Сканируем папку, получаем iteratable (нужно закрыть)

            for entry in self.folderfiles:  # "Итерируемся" через итератор
                ename = entry.name          # property — оказывается целый метод!
            #                                 `file` is an DirEntry!!
                if entry.is_file():         # Если файл, то нам нужны только "поддерживаемые" картинки.
                    if (ename.find(".png") != -1 or ename.find(".jpg") != -1 or ename.find(".jpeg") != -1
                            or ename.find(".gif") == -1 or ename.find(".webp")):
                        self.filelist.append(entry)
                elif entry.is_dir():        # Иначеесли это директория нужно записать это в директории соответсвенно.
                    self.folderlist.append(entry)


    def update_path(self, path: str):
        self.__init__(path)

    @property  # ВАУ, ЭТО-ЖЕ ПРОПЕРТИ!!!
    def direntrs(self):
        self.from_folder = self.folderlist + self.filelist  # TODO: sorting
        return self.from_folder


if __name__ == "__main__":
    # Напишу 12 чтобы доказать что этот код реален
    12

    file_mang = FileGetter(EXAMPLE_PATH_FLD)

    output_str = "["

    for entry in file_mang.direntrs:
        output_str += entry.name + ", "
    output_str = output_str.removesuffix(", ")
    output_str += "]"
    # TODO: Делаю это всё очень тупым путём. Нужно отсортировать каждую часть, сделать это всё в один список и только
    # потом сделать этот список в строку
    # ...только оно уже всё отсортированно?
    # Я хз, надо что-то решить :Р
    print(output_str)

    app = QApplication([])

    #print(QMovie().supportedFormats())  # Только gif и webp

    window = MainWindow()
    #window.show()

    app.exec()
