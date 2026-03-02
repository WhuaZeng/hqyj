import sys
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QPixmap
from PyQt5.QtWidgets import QWidget,QApplication,QLabel

class Widget(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("鼠标点击和移动事件")
        self.lab = QLabel("点击鼠标",self)
        self.lab.move(100,70)

        self.pic_lab = QLabel(self)
        self.pic_lab.setGeometry(100,120,200,200)

        self.pic_lab.setPixmap(QPixmap("../images/light_on.jpg"))

        self.setMouseTracking(True)

    def mousePressEvent(self, a0):
        x = a0.x()
        y = a0.y()
        self.lab.moove(x,y)

        if a0.button() == Qt.LeftButton:
            print("点击的是左键")
        elif a0.button() == Qt.RightButton:
            print("点击的是右键")
        elif a0.button() == Qt.MidButton:
            print("点击的是中间按键")

if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Widget()
    w.show()
    sys.exit(app.exec_())
