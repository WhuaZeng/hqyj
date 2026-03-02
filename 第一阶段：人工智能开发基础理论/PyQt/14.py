import sys
from PyQt5.QtCore import QDir,QProcess
from PyQt5.QtGui import QIcon
from PyQt5.QtWidgets import QApplication,QWidget,QListWidgetItem

from file_browser_ui import Ui_Form

class fileBrowser(QWidget,Ui_Form):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

        self.path_edit.setText("./")
        self.dir = QDir()
        self.show_dir()
        self.slot_init()

    def slot_init(self):
        self.back_btn.clicked.connect(self.back_btn_slot)
        self.listWidget.itemDoubleClicked.connect(self.update_dir)

    def back_btn_slot(self):
        result = self.dir.cdup()
        if result:
            path = self.dir.absolutePath()
            self.path_edit.setText(path)
            self.show_dir()

    def update_dir(self,item):
        result = self.dir.cd(item.text())
        if result:
            path = self.dir.absolutePath()
            self.path_edit.setText(path)
            self.show_dir()
        else:
            filepath = self.dir.absolutePath() + "/" + item.text()
            self.process = QProcess(self)

            argv = []
            argv.append("notepad.py")
            argv.append(filepath)
            self.process.start("python",argv)

    def show_dir(self):
        self.listWidget.clear()
        self.dir.setPath(self.path_edit.text())
        Dir_filter = QDir.AllEntries | QDir.NoDotAndDotDot
        sortFilter = QDir.DirsFirst
        self.filter_list = self.dir.entryInfoList(Dir_filter,sortFilter)
        for i in self.fileinfo_list:
            item = QListWidgetItem()
            if i.isDir():
                item.setIcon(QIcon("../images/icon/dir.png"))
            elif i.isFile():
                item.setIcon(QIcon("../images/icon/file.png"))
            item.setText(i.fileName())
            self.listWidget.addItem(item)

if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = filBrowser()
    w.show()
    sys.exit(app.exec_())
