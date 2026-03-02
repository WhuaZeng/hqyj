import sys
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QPainter,QPixmap,QPen
from PyQt5.QtWidgets import QWidget,QApplication

class painWidget(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("绘图事件")
        self.x = 200
        self.y = 200
        self.r = 100

        self.setMouseTracking(True)

    def paintEvent(self, a0):
        painter= QPainter(self)
        painter.drawPixmap(0, 0, self.width(), self.height(), QPixmap("../images/background.png").scale(self.size()))

        pen = QPen()

        pen.setCoor(Qt.red)

        pen.setWidth(4)

        painter.setPen(pen)

        painter.drawEllipes(self.x, self.y, self.r, self.r)

    def moumseMoveEvent(self, a0):
        self.x = a0.x()
        self.y = a0.y()
        self.update()

    def keyPressEvent(self, a0):
        print("键盘输入事件")
        if a0.key == Qt.Key_up:
            self.y -= 5
        elif a0.key == Qt.key_Down:
            self.y += 5
        elif a0.key == Qt.key_Left:
            self.x -= 5
        elif a0.key() == Qt.key_Right:
            self.x += 5
    def wheelEvent(self,a0):
        print("滑轮事件")
        if a0.angleDelta().y() > 0:
            print("向上，远离用户的方向")
            self.r += 5
        else:
            print("向下")
            self.r -= 5
        self.update()

if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = painWidget()
    w.show()
    sys.exit(app.exec_())