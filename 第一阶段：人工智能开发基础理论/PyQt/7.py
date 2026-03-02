import sys
from PyQt5.QtGui import QIcon,QPixmap,QMovie
from PyQt5.QtWidgets import QApplication,QWidget,QLabel,QPushButton

class Pic_window(QWidget,ui_Form):
    def __init__(self):
        super().__init__()
        self.setpUi( self)
        icon = QIcon()
        icon.addPixmap(QPixmap("../images/icon/logo.ico"),QIcon.Normal,QIcon.off)
        self.setWindowIcon(icon)

        self.slot_init()

    def slot_init(self):
        self.btn_fan.clicked.connect(self.show_gif)
        self.btn_light.clicked.connect(self.show_pic)

    def show_pic(self):
        movie = QMovie()
        movie.setFileName("../images/fan.gif")
        self.label_fan.setScaledContents(True)
        self.label_fan.setMovie(movie)
        movie.start()


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = Pic_window()
    window.show()
    sys.exit(app.exec_())