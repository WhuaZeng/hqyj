import sys
from PyQt5.QtWidgets import QApplication,QWidget,QPushButton,QTextBrowser

class Widgets(QWidget):
    def __init__(self):
        super().__init__()
        self.ui_init()
        self.setWindowTitle("故宫介绍")
        self.resize(450,300)
        self.move(200,200)
        self.slot_init()

    def ui_init(self):
        self.show_btn = QPushButton(self)

        self.show_btn.setText("故宫")
        self.show_btn.setGeometry(10,100,100,30)

        self.show_txt = QTextBrowser(self)
        self.show_txt.setGeometry(200,40,200,200)

    def slot_init(self):
        self.show_btn.clicked.connect(self.show_info)

    def show_info(self):
        self.show_txt.setText("故宫建筑群以中轴线为中心，布局严谨有序，体现了中国古代建筑的艺术风格和哲学思想。"
                              "屋顶上铺着黄色的琉璃瓦，在阳光下闪闪发光，显得气势磅礴；红色的墙面上，雕刻着各种图案，细节精致。"
                              "故宫的建筑风格典雅瑰丽，展现了中国古代建筑的高超技艺和独特魅力。")

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = Widgets()
    window.show()
    app.exec()

