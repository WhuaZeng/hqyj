import sys
from PyQt5.QtWidgets import QApplication,QWidget,QPushButton,QMessageBox,QLCDNumber
from PyQt5.QtCore import QTimer,QTime

class Widget(QWidget):
    def __init__(self):
        super().__init__()
        self.ui_init()

    def ui_init(self):
        self.count = 5
        self.time = QTime(0,0,0)
        self.start_time = self.time.addSecs(self.count).toString("hh:mm:ss")

        self.show_lcd = QLCDNumber(self)
        self.show_lcd.setDigitCount(8)
        self.show_lcd.display(self.start_time)

        self.show_lcd.setGeometry(100,30,200,30)

        self.btn = QPushButton("开始倒计时",self)
        self.btn.setGeometry(120,80,160,30)

        self.btn.clicked.connect(self.start_timer)

        self.timer =QTimer(self)
        self.timer.setInterval(1000)
        self.timer.timeout.connect(self.update_time)

    def start_timer(self):
        if self.btn.text() == "开始倒计时":
            self.timer.start()
            self.btn.setText("暂停倒计时")

        elif self.btn.text() == "暂停倒计时":
            self.timer.stop()
            self.btn.setText("开始倒计时")

    def update_time(self):
        self.count -= 1
        if self.count < 0:
            QMessageBox.information(self,"倒计时","比赛结束！")
            self.time.stop()
        else:
            self.current_time = self.time.addSecs(self.count).toString("hh:mm:ss")
            self.show_lcd.display(self.current_time)

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = Widget()
    window.show()
    sys.exit(app.exec_())