import sys
from PyQt5.QtCore import pyqtSignal
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QMessageBox


class indexWidget(QWidget):
    def __init__(self):
        super().__init__()
        self.ui_init()
        self.slot_init()

    def ui_init(self):
        self.setWindowTitle("主界面")
        self.login_btn = QPushButton("登录", self)
        self.login_btn.setGeometry(200, 50, 100, 40)

        self.reg_btn = QPushButton("注册", self)
        self.reg_btn.setGeometry(200, 120, 100, 40)

        self.exit_btn = QPushButton("退出", self)
        self.exit_btn.setGeometry(200, 190, 100, 40)

        self.login_show = loginWidget()
        self.reg_show = regWidget()

    def slot_init(self):
        self.login_btn.clicked.connect(self.login_wid)
        self.reg_btn.clicked.connect(self.reg_wid)
        self.exit_btn.clicked.connect(self.exit_close)

        self.login_show.send_index.connect(self.show)
        self.reg_show.send_index.connect(self.show)

    def login_wid(self):
        self.close()
        self.login_show.show()

    def reg_wid(self):
        self.close()
        self.reg_show.show()

    def exit_close(self):
        self.result = QMessageBox.question(self, "提示", "确定要退出吗", QMessageBox.Yes | QMessageBox.No)
        if self.result == QMessageBox.Yes:
            sys.exit(0)
        else:
            pass


class loginWidget(QWidget):
    send_index = pyqtSignal()

    def __init__(self):
        super().__init__()
        self.setWindowTitle("登录界面")
        self.exit_index_btn = QPushButton("返回主界面", self)
        self.exit_index_btn.setGeometry(200, 180, 100, 40)
        self.exit_index_btn.clicked.connect(self.indexwid_show)

    def indexwid_show(self):
        self.close()
        self.send_index.emit()


class regWidget(QWidget):
    send_index = pyqtSignal()

    def __init__(self):
        super().__init__()
        self.setWindowTitle("注册界面")
        self.exit_index_btn = QPushButton("返回主界面", self)
        self.exit_index_btn.setGeometry(200, 180, 100, 40)
        self.exit_index_btn.clicked.connect(self.indexwid_show)

    def indexwid_show(self):
        self.close()
        self.send_index.emit()


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = indexWidget()
    window.show()
    sys.exit(app.exec_())