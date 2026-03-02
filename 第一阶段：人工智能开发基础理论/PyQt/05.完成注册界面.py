import sys
from PyQt5.QtWidgets import QApplication,QWidget,QPushButton,QLineEdit,QLabel,QMessageBox
from PyQt5 import QtGui,QtCore


class MyWindow(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("注册界面")
        self.ui_init()
        self.slot_init()

    def ui_init(self):
        self.username = QLabel("用户名",self)
        self.username.setGeometry(10,20,100,40)

        self.username_edit = QLineEdit(self)
        self.username_edit.setGeometry(150,20,200,40)

        self.username_edit.setMaxLength(11)

        # int_validator = QtGui.QIntValidator()
        # RegExp = QtGui.QRegExpvalidator()
        # Double_validator = QtGui.QDoubleValidator()

        reg_exp = QtCore.QRegExp("^\d{0,11}$")
        reg_exp_validator = QtGui.QRegExpValidator(reg_exp)
        self.username_edit.setValidator(reg_exp_validator)

        self.password = QLabel("密码",self)
        self.password.setGeometry(10,80,100,40)

        self.password_edit = QLineEdit(self)
        self.password_edit.setGeometry(150,80,200,40)

        self.password_edit.setMaxLength(6)
        self.password_edit.setEchoMode(QLineEdit.Password)

        self.reg_btn = QPushButton("注册",self)
        self.reg_btn.setGeometry(10,140,160,40)

        self.clear_btn = QPushButton("清空",self)
        self.clear_btn.setGeometry(180,140,160,40)

    def slot_init(self):
        self.reg_btn.clicked.connect(self.reg_slot)
        self.clear_btn.clicked.connect(self.clear_slot)

    def reg_slot(self):
        username = self.username_edit.text()
        password = self.password_edit.text()
        if username == "" or password == "":
            QMessageBox.warning(self,"提示","用户名或密码不能为空")
        elif 0 < len(username) < 11:
            QMessageBox.warning(self,"提示","用户名长度不能小于11位")
        elif 0 < len(password) < 6:
            QMessageBox.warning(self,"提示","密码长度不能小于6位")
        else:
            with open("user.txt",mode = "a+",encoding = "utf-8") as f:
                info = username + ":" + password + "\n"
                f.write(info)
                QMessageBox.information(self,"提示","注册成功")

    def clear_slot(self):
        self.username_edit.clear()
        self.password_edit.clear()

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = MyWindow()
    window.show()
    sys.exit(app.exec())