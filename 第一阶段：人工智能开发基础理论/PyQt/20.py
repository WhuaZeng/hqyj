import sys
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication,QWidget

class keyEvent(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("键盘输入事件")

    def keyPressEvent(self, a0):
        print(a0)

        key = a0.key()
        print(f'key = {key}')

        modifiers = a0.modifiers()
        print(f'modifiers = {modifiers}')

        if modifiers == Qt.ShiftModifier | Qt.ControlModifier:
            print('按下了shift + ctrl键')

if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = keyEvent()
    w.show()
    sys.exit(app.exec_())
