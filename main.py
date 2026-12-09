import os

from PySide6.QtCore import Qt, QPoint, QSize, Qt
from PySide6.QtGui import QAction, QPixmap, QImage, QBitmap, QIcon
from PySide6.QtWidgets import QApplication, QWidget, QPushButton, QMainWindow, QLabel, QMenu, QSizePolicy, QToolButton

import sys

WINDOW_STANDARD_HEIGHT = 480
EXAMPLE_PATH_FLD = "C:\\Users\\Алька\\Pictures"


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.did_things = False

        self.btn = QToolButton()  # Используем toolbutton для отображения кнопки с картинкой
        self.btn.setText("Testbtntext")

        self.test_photo = QPixmap("C:\\Users\\Алька\\Pictures\\PHONE\\IMG_20261115_230506.jpg")
        self.test_photo = self.test_photo.scaledToHeight(WINDOW_STANDARD_HEIGHT)  # Безполезно. Нужно начать
        # использовать QSize
        self.test_icon = QIcon(self.test_photo)
        self.btn.setIcon(self.test_icon)
        self.btn.setIconSize(self.test_photo.size())
        self.btn.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextUnderIcon)
        #self.test_photo2 = QBitmap("C:\\Users\\Алька\\Pictures\\PHONE\\IMG_20261115_230506.jpg")
        #self.test_photo2 = self.test_photo2.scaledToHeight(WINDOW_STANDARD_HEIGHT)
        self.label = QLabel()
        #self.label2 = QLabel()
        #self.label2.setPixmap(self.test_photo2)

        #self.label.show()
        self.btn.show()
        #self.label2.show()

        # Сигналы делают с помощью `connect`
        #self.button.clicked.connect(self.many_things)

    #def many_things(self):
    #        if self.did_things: return
    #        self.did_things = True

    #self.button.close()
    #self.setCentralWidget(self.label)


if __name__ == "__main__":
    # Напишу 12 чтобы доказать что этот код реален
    12

    all_files = os.listdir(EXAMPLE_PATH_FLD)
    all_files.sort()
    all_files.remove("desktop.ini")
    #print(all_files)

    mod_list = []

    for path in all_files:
        if (path.find(".png") != -1 or path.find(".jpg") != -1
                or path.find(".jpeg") != -1 or path.find(".gif") == -1 or path.find(".webp")):
            mod_list.append(path)

    #print(mod_list)

    app = QApplication(sys.argv)

    window = MainWindow()
    #window.show()

    app.exec()
