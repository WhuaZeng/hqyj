import sys
from PyQt5.QtGui import QPalette,QBrush,QPixmap
from PyQt5.QtWidgets import QApplication,QWidget,QPushButton,QLabel

class Widget(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("背景图片设置")

        set.btn = QPushButton("按钮",self)
        self.btn.setGeometry(100,20,200,50)
        self.btn.setStyleSheet("border-image:url(../images/btn.png)")

        self.palette = QPalette()
        self.palette.setBrush(QPalette.Background,QBrush(QPixmap("../images/HQYJ.png").scaled(self.size())))
        self.setPalette(self.palette)

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = Widget()
    window.show()
    sys.exit(app.exec_())

