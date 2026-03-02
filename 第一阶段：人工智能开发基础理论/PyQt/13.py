import sys
from PyQt5.QtCore import QFile, QFileInfo
from PyQt5.QtGui import QIcon, QKeySequence,QColor
from PyQt5.QtWidgets import (QMainWindow, QApplication, QMenuBar, QMenu, QAction, QToolBar, QToolButton,
                             QTextEdit, QMessageBox, QFileDialog, QFontDialog, QColorDialog)

class My_MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.file_name = "无标题-记事本"
        self.file_path = ""
        self.resize(400,500)

        self.ui_init()
        self.slot_init()

    def ui_init(self):
        self.setWindoeTitle(self.file_name)
        self.setWindowIcon(QIcon("../images/icon/1.png"))

        self.menu_bar = QMenuBar(self)

        self.file_menu = QMenu("文件(F)",self)
        self.menu_bar.addMenu(self.file_menu)

        self.edit_menu = QMenu("编辑(E)",self)
        self.menu_bar.addMenu(self.edit_menu)

        self.new_action = QAction("新建(N)",self)
        self.new_action.setIcon(QIcon("../images/icon/new.png"))
        self.new_action.setShortcut(QKeySequence.New)
        self.file_menu.addAction(self.new_action)

        self.open_action = QAction("打开(O)",self)
        self.open_action.setIcon(QIcon("../images/icon/open.png"))
        self.open_action.setShortcut(QKeySequence.Open)
        self.file_menu.addAction(self.open_action)

        self.save_action = QAction("保存(S)",self)
        self.save_aaction.setIcon(QIcon("../images/icon/save.png"))
        self.save_action.steShortcut(QKeySequence.Save)
        self.file_menu.addAction(self.save_action)

        self.saveAs_action = QAction(QIcon("../images/icon/saveAs.png"),"另存为(A)",self)
        self.saveAs_action.setShortcut(QKeySequence.SaveAs)
        self.file_menu.addAction(self.saveAs_action)

        self.copy_action = QAction(QIcon("../images/icon/copy.png"),"复制(C)",self)
        self.copy_action.setShortcut(QKeySequence.Copy)
        self.edit_menu.addAction(self.copy_action)

        self.paste_action = QAction(QIcon("../images/icon/paste.png"),"粘贴(P)",self)
        self.paste_action.setShortcut(QKeySequence.Paste)
        self.edit_menu.addAction(self.paste_action)

        self.cut_action = QAction(QIcon("../images/icon/cut.png"),"剪切(C)",self)
        self.copy_action.setShortcut(QKeySequence.Cut)
        self.edit_menu.addAction(self.cut_action)

        self.undo_action = QAction(QIcon("../images/icon/undo.png"),"撤销(U)",self)
        self.undo_action.setShortcut(QKeySequence.Undo)
        self.edit_menu.addAction(self.undo_action)

        self.redo_action = QAction(QIcon("../images/icon/redo.png"),"恢复(R)",self)
        self.redo_action.setShortcut(QKeySequence.Redo)
        self.edit_menu.addAction(self.redo_action)

        self.tool_bar = QToolBar(self)

        self.tool_bar.addAction(self.new_action)
        self.tool_bar.addAction(self.save_action)

        self.font_btn = QToolButton(self)
        self.font_btn.setIcon(QIcon("../images/icon/font.png"))
        self.tool_bar.addWidget(self.font_btn)

        self.color_btn = QToolButton(self)
        self.color_btn.setIcon(QIcon("../images/icon/color.png"))
        self.tool_bar.addWidget(self.color_btn)

        self.text_edit = QTextEdit(self)
        self.setCentralWidget(self.text_edit)

    def slot_init(self):
        self.new_action.triggered.connect(self.new_action_slot)
        self.open_action.triggered.connect(self.open_action_slot)
        self.save_action.triggered.connect(self.save_action_slot)
        self.saveAs_action.triggered.connect(self.saveAs_action_slot)

        self.copy_action.triggered.connect(self.text_edit.copy)
        self.paste_action.trigered.connect(self.text_edit.paste)
        self.cut_action.triggered.connect(self.text_edit.cut)
        self.undo_action.triggered.connect(self.text.edit.undo)
        self.redo_action.triggered.connect(self.text.edit.redo)

        self.font_btn.clicked.connect(self.font_slot)
        self.color_btn.clicked.connect(self.color_slot)

        self.text_edit.textChanged.connect(self.update_title)

    def new_action_slot(self):
        result = self.text_edit.document().isModified()
        if result:
            btn_res = QMessageBox.question(self,"提示","是否保存当前修改内容",
                                           QMessageBox.Yes | QMessageBox.No | QMessageBox.Cancel)
            if btn_res == QMessageBox.Yes:
                self.save_action_slot()
                self.text_edit.clear()
                self.file_name = "无标题-记事本"
                self.setWindowTitle(self.file_name)
            elif btn_res == QMessageBox.No:
                self.text_edit.clear()
                self.file_name = "无标题-记事本"
                self.setWindowTitle(self.file_name)
        else:
            self.text_edit.clear()
            self.file_name = "无标题-记事本"
            self.setWindowTitle(self.file_name)

    def open_action_slot(self):
        result = self.text_edit.document().ismodified()
        if result:
            btn_res = QMessageBox.question(self,"记事本","是否保存当前修改内容？",
                                           QMessageBox.Yes | QMessageBox.No | QMessageBox.Cancel)
            if btn_res == QMessageBox.Yes:
                self.save_action_slot()
                self.open_file()
            elif btn_res == QMessageBox.No:
                self.open_file()
        else:
            self.open_file()

    def open_file(self):
        self.file_path = QFileDialog.getOpenFileName(self,"打开","./","记事本TXT(*.txt)")[0]
        print(self.file_path)

        fs = QFile(self.file_path)
        fs.open(QFile.ReadOnly)
        if fs.isOpen():
            data = fs.readAll()
            self.text_edit.setText(bytearray(data).decode('utf-8'))
            self.file_name = QFileInfo(self.file_path).fileName()
            fs.close()
        else:
            print("文件未打开")

    def save_action_slot(self):
        if self.file_name == "无标题-记事本":
            self.saveAs_action_slot()
        else:
            fs = QFile(self.file_path)
            fs.open(QFile.WriteOnly)
            if fs.isopen():
                text = self.text_edit.toPlainText()
                fs.write(text.encode('utf-8'))
                self.file_name = QFileInfo(self.file_path).fileName()
                self.setWindowTitle(self.file_name)
                fs.close()
                self.text_edit.document().setModified(False)
            else:
                print("文件保存失败！")

    def saveAs_action_slot(self):
        self.file_path = QFileDialog.getSaveFileName(self,"另保存","./","记事本TXT(*.txt)")[0]
        fs = QFile(self.file_path)
        fs.open(QFile.WriteOnly)
        if fs.isOpen():
            text = self.text_edit.toPlainText()
            fs.write(text.encode('utf-8'))
            self.file_name = QFileInfo(self.file_path).fileName()
            self.setWindowTitle(self.file_name)
            fs.close()
            self.text_edit.document().setModified(False)
        else:
            print("文件另存为失败！")

    def font_slot(self):
        font = QFontDialog.getFont(self)[0]
        self.text_edit.setCurrentFont(font)

    def color_slot(self):
        color = QColorDialog.getColor(QColor(),self)
        self.text_edit.setTextColor(color)

    def update_title(self):
        self.setWindowTitle("*" + self.file_name)

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = My_MainWindow()
    window.show()
    sys.exit(app.exec_())