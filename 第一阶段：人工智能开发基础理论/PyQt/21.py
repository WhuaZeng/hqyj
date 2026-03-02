import sys
from PyQt5.QtCore import QEvent
from PyQt5.QtWidgets import QApplication,QWidget,QLineEdit

class myLineEdit(QLineEdit):
    def __init__(self):
        super().__init__()

    def keyPressEvent(self, a0):
        data = a0.text()
        print("按下的键：{}".format(data))
        if "0" <= data <= "9":
            self.setText(self.text() + data)


class Widget(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("编辑框的输入限制")

        self.edit = myLineEdit()
        self.edit.setParent(self)
        self.edit.setGeometry(100,50,200,40)

        self.edit.installEventFilter(self)

    def eventFilter(self, a0, a1):
        if a0 == self.edit:
            if a1.type() == QEvent.KeyPress:
                print("事件过滤函数中的，输入事件")
                return True
            else:
                return super(Widget, self).eventFilter(a0, a1)
        else:
            return super(Widget, self).eventFilter(a0, a1)

if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Widget()
    w.show()
    sys.exit(app.exec_())
