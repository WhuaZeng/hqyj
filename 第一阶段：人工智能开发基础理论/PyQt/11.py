import random
import sys
from PyQt5.QtCore import QTimer
from PyQt5.QtWidgets import QApplication,QWidget,QPushButton,QProgressBar,QMessageBox

class Widget(QWidget):
    def __init__(self):
        super().__init__()
        self.ui_init()
        self.slot_init()

    def ui_init(self):
        self.setWindowTitle("模拟资源下载")
        self.progress_bar = QProgressBar(self)
        self.progress_bar.setGeometry(100,30,300,30)

        self.progress_bar.setRange(0,100)
        self.progress_bar.setValue(0)

        self.btn = QPushButton("开始下载",self)
        self.btn.setGeometry(150,80,150,30)

    def slot_init(self):
        self.btn.clicked.connect(self.start_timer)

        self.timer = QTimer(self)
        self.timer.setInterval(1000)
        self.timer.timeout.connect(self.update_value)

    def start_timer(self):
        if self.btn.text() == "开始下载":
            self.timer.start()
            self.btn.setText("暂停下载")
            print("开始下载，定时器开启")
        else:
            self.timer.stop()
            self.btn.setText("开始下载")
            print("暂停下载，定时器关闭")

    def update_value(self):
        self.random_num = random.randint(0,10)
        self.cur_num = self.progress_bar.value()
        self.update_num = self.cur_num + self.random_num
        if self.cur_num +self.random_num >= 100:
            self.progress_bar.setValue(100)
            self.timer.stop()
            QMessageBox.information(self,"资源下载","资源下载完成！")
        else:
            self.progress_bar.setValue(self.update_num)

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = Widget()
    window.show()
    sys.exit(app.exec_())
