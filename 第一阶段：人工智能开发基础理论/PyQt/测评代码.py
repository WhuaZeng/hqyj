import sys
from PyQt5.QtWidgets import QApplication,QWidget,QPushButton,QTextBrowser

class Widget(QWidget):
    def __init__(self):
        super().__init__()
        # self.Qwidget()
        self.resize(400,300)
        self.input_1()
        self.input_2()

    def input_1(self):
        self.btn = QPushButton(self)
        self.btn.setGeometry(140,20,120,30)
        self.btn.setText("按钮")

        self.text = QTextBrowser(self)
        self.text.setGeometry(100,100,200,100)

    def input_2(self):
        self.btn.clicked.connect(self.text_info)

    def text_info(self):
        self.text.setText("Hello,PyQt5!")

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = Widget()
    window.show()
    app.exec()
