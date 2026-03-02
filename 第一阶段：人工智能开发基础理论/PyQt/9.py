import sys
from PyQt5.QtWidgets import QApplication,QWidget,QLabel
from PyQt5.QtCore import QTimer,QDateTime

class Window(QWidget):
    def __init__(self):
        super().__init__()
        self.ui_init()

    def ui_init(self):
        self.setWindowTitle("PyQt5定时器demo1")
        self.setGeometry(700,400,400,150)

        self.showtime_label = QLabel("PyQt5定时器demo1", self)
        self.showtime_label.setGeometry(100,50,130,30)

        self.timer =QTimer(self)
        self.timer.setInterval(1000)
        self.timer.timeout.connect(self.update_time)
        self.timer.start()

    def update_time(self):
        self.current_time = QDateTime.currentDateTime().toString("hh:mm:ss")
        self.showtime_label.setText(self.current_time)

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = Window()
    window.show()
    sys.exit(app.exec_())
