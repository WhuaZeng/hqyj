import sys
import time
import threading
import re
import json
from PyQt5.QtWidgets import *
from PyQt5.QtCore import *
from PyQt5.QtGui import *


def log_operation(func):
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        print(f"操作 {func.__name__} 执行时间: {end_time - start_time:.2f}秒")
        return result

    return wrapper


def validate_input(func):
    def wrapper(self, *args, **kwargs):
        try:
            return func(self, *args, **kwargs)
        except Exception as e:
            QMessageBox.warning(self, "输入错误", f"数据验证失败: {str(e)}")
            return None

    return wrapper



class StudentManagementError(Exception):
    pass


class ValidationError(StudentManagementError):
    pass



class Student:
    def __init__(self, student_id, name, age, gender, grade, phone, email):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.gender = gender
        self.grade = grade
        self.phone = phone
        self.email = email

    def to_dict(self):
        return {
            'student_id': self.student_id,
            'name': self.name,
            'age': self.age,
            'gender': self.gender,
            'grade': self.grade,
            'phone': self.phone,
            'email': self.email
        }

    @classmethod
    def from_dict(cls, data):
        return cls(**data)



class StudentManager(QObject):
    data_changed = pyqtSignal()

    def __init__(self):
        super().__init__()
        self.students = {}
        self.filename = "students.json"
        self.load_data()


    def load_data(self):
        try:
            with open(self.filename, 'r', encoding='utf-8') as f:
                data = json.load(f)
                for student_data in data.values():
                    student = Student.from_dict(student_data)
                    self.students[student.student_id] = student
        except FileNotFoundError:
            self.students = {}
        except Exception as e:
            raise StudentManagementError(f"加载数据失败: {str(e)}")

    def save_data(self):
        try:
            data = {sid: student.to_dict() for sid, student in self.students.items()}
            with open(self.filename, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
        except Exception as e:
            raise StudentManagementError(f"保存数据失败: {str(e)}")


    @staticmethod
    def validate_student_data(student_id, name, age, phone, email):
        if not re.match(r'^\d{10}$', student_id):
            raise ValidationError("学号必须是10位数字")

        if not re.match(r'^[\u4e00-\u9fa5a-zA-Z]{2,20}$', name):
            raise ValidationError("姓名必须是2-20位中英文字符")

        if not re.match(r'^\d{1,2}$', str(age)) or not (10 <= int(age) <= 60):
            raise ValidationError("年龄必须是10-60之间的数字")

        if not re.match(r'^1[3-9]\d{9}$', phone):
            raise ValidationError("手机号格式不正确")

        if not re.match(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$', email):
            raise ValidationError("邮箱格式不正确")


    @log_operation
    @validate_input
    def add_student(self, student_id, name, age, gender, grade, phone, email):
        self.validate_student_data(student_id, name, age, phone, email)

        if student_id in self.students:
            raise ValidationError("学号已存在")

        student = Student(student_id, name, age, gender, grade, phone, email)
        self.students[student_id] = student
        self.save_data()
        self.data_changed.emit()
        return student

    @log_operation
    def delete_student(self, student_id):
        if student_id in self.students:
            del self.students[student_id]
            self.save_data()
            self.data_changed.emit()
            return True
        return False

    @log_operation
    @validate_input
    def update_student(self, student_id, name, age, gender, grade, phone, email):
        if student_id not in self.students:
            raise ValidationError("学生不存在")

        self.validate_student_data(student_id, name, age, phone, email)

        student = self.students[student_id]
        student.name = name
        student.age = age
        student.gender = gender
        student.grade = grade
        student.phone = phone
        student.email = email

        self.save_data()
        self.data_changed.emit()
        return student

    def search_students(self, keyword):
        results = []
        for student in self.students.values():
            if (keyword.lower() in student.name.lower() or
                    keyword in student.student_id or
                    keyword in student.grade):
                results.append(student)
        return results

    def get_all_students(self):
        return list(self.students.values())


class SaveWorker(QThread):
    finished = pyqtSignal(bool)

    def __init__(self, save_function):
        super().__init__()
        self.save_function = save_function

    def run(self):
        try:
            self.save_function()
            self.finished.emit(True)
        except:
            self.finished.emit(False)


class StudentManagementSystem(QMainWindow):
    def __init__(self):
        super().__init__()
        self.manager = StudentManager()
        self.init_ui()
        self.setup_connections()

    def init_ui(self):
        self.setWindowTitle("学生管理系统")
        self.setGeometry(100, 100, 1000, 600)

        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        layout = QVBoxLayout(central_widget)

        search_layout = QHBoxLayout()
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("输入学号、姓名或班级进行搜索...")
        search_button = QPushButton("搜索")
        search_layout.addWidget(QLabel("搜索:"))
        search_layout.addWidget(self.search_input)
        search_layout.addWidget(search_button)
        search_layout.addStretch()

        button_layout = QHBoxLayout()
        self.add_button = QPushButton("添加学生")
        self.edit_button = QPushButton("编辑学生")
        self.delete_button = QPushButton("删除学生")
        self.refresh_button = QPushButton("刷新")

        button_layout.addWidget(self.add_button)
        button_layout.addWidget(self.edit_button)
        button_layout.addWidget(self.delete_button)
        button_layout.addWidget(self.refresh_button)
        button_layout.addStretch()

        self.table = QTableWidget()
        self.table.setColumnCount(7)
        self.table.setHorizontalHeaderLabels(["学号", "姓名", "年龄", "性别", "班级", "电话", "邮箱"])
        self.table.setSelectionBehavior(QAbstractItemView.SelectRows)

        layout.addLayout(search_layout)
        layout.addLayout(button_layout)
        layout.addWidget(self.table)

        self.statusBar().showMessage("就绪")

        self.refresh_table()

    def setup_connections(self):
        self.add_button.clicked.connect(self.show_add_dialog)
        self.edit_button.clicked.connect(self.show_edit_dialog)
        self.delete_button.clicked.connect(self.delete_selected_student)
        self.refresh_button.clicked.connect(self.refresh_table)
        self.search_input.returnPressed.connect(self.search_students)
        self.manager.data_changed.connect(self.refresh_table)

    def refresh_table(self):
        students = self.manager.get_all_students()
        self.table.setRowCount(len(students))

        for row, student in enumerate(students):
            self.table.setItem(row, 0, QTableWidgetItem(student.student_id))
            self.table.setItem(row, 1, QTableWidgetItem(student.name))
            self.table.setItem(row, 2, QTableWidgetItem(str(student.age)))
            self.table.setItem(row, 3, QTableWidgetItem(student.gender))
            self.table.setItem(row, 4, QTableWidgetItem(student.grade))
            self.table.setItem(row, 5, QTableWidgetItem(student.phone))
            self.table.setItem(row, 6, QTableWidgetItem(student.email))

    def search_students(self):
        keyword = self.search_input.text().strip()
        if keyword:
            results = self.manager.search_students(keyword)
            self.table.setRowCount(len(results))

            for row, student in enumerate(results):
                self.table.setItem(row, 0, QTableWidgetItem(student.student_id))
                self.table.setItem(row, 1, QTableWidgetItem(student.name))
                self.table.setItem(row, 2, QTableWidgetItem(str(student.age)))
                self.table.setItem(row, 3, QTableWidgetItem(student.gender))
                self.table.setItem(row, 4, QTableWidgetItem(student.grade))
                self.table.setItem(row, 5, QTableWidgetItem(student.phone))
                self.table.setItem(row, 6, QTableWidgetItem(student.email))

    def show_add_dialog(self):
        dialog = StudentDialog(self)
        if dialog.exec_() == QDialog.Accepted:
            self.statusBar().showMessage("学生添加成功")

    def show_edit_dialog(self):
        current_row = self.table.currentRow()
        if current_row == -1:
            QMessageBox.warning(self, "警告", "请先选择要编辑的学生")
            return

        student_id = self.table.item(current_row, 0).text()
        student = self.manager.students.get(student_id)

        if student:
            dialog = StudentDialog(self, student)
            if dialog.exec_() == QDialog.Accepted:
                self.statusBar().showMessage("学生信息更新成功")

    def delete_selected_student(self):
        current_row = self.table.currentRow()
        if current_row == -1:
            QMessageBox.warning(self, "警告", "请先选择要删除的学生")
            return

        student_id = self.table.item(current_row, 0).text()

        reply = QMessageBox.question(self, "确认删除",
                                     f"确定要删除学号为 {student_id} 的学生吗？",
                                     QMessageBox.Yes | QMessageBox.No)

        if reply == QMessageBox.Yes:
            if self.manager.delete_student(student_id):
                self.statusBar().showMessage("学生删除成功")
            else:
                QMessageBox.warning(self, "错误", "删除失败")


class StudentDialog(QDialog):
    def __init__(self, parent=None, student=None):
        super().__init__(parent)
        self.student = student
        self.manager = parent.manager
        self.init_ui()

        if student:
            self.fill_data()

    def init_ui(self):
        self.setWindowTitle("学生信息" if self.student else "添加学生")
        self.setModal(True)
        layout = QFormLayout(self)

        self.student_id = QLineEdit()
        self.name = QLineEdit()
        self.age = QSpinBox()
        self.age.setRange(10, 60)
        self.gender = QComboBox()
        self.gender.addItems(["男", "女"])
        self.grade = QLineEdit()
        self.phone = QLineEdit()
        self.email = QLineEdit()

        if self.student:
            self.student_id.setText(self.student.student_id)
            self.student_id.setEnabled(False)

        layout.addRow("学号:", self.student_id)
        layout.addRow("姓名:", self.name)
        layout.addRow("年龄:", self.age)
        layout.addRow("性别:", self.gender)
        layout.addRow("班级:", self.grade)
        layout.addRow("电话:", self.phone)
        layout.addRow("邮箱:", self.email)

        buttons = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        buttons.accepted.connect(self.accept_data)
        buttons.rejected.connect(self.reject)
        layout.addRow(buttons)

    def fill_data(self):
        if self.student:
            self.student_id.setText(self.student.student_id)
            self.name.setText(self.student.name)
            self.age.setValue(int(self.student.age))
            self.gender.setCurrentText(self.student.gender)
            self.grade.setText(self.student.grade)
            self.phone.setText(self.student.phone)
            self.email.setText(self.student.email)

    def accept_data(self):
        try:
            data = {
                'student_id': self.student_id.text().strip(),
                'name': self.name.text().strip(),
                'age': self.age.value(),
                'gender': self.gender.currentText(),
                'grade': self.grade.text().strip(),
                'phone': self.phone.text().strip(),
                'email': self.email.text().strip()
            }


            if self.student:
                worker = SaveWorker(lambda: self.manager.update_student(**data))
            else:
                worker = SaveWorker(lambda: self.manager.add_student(**data))

            worker.finished.connect(self.on_save_finished)
            worker.start()

            QMessageBox.information(self, "提示", "数据保存中...")

        except Exception as e:
            QMessageBox.warning(self, "错误", f"操作失败: {str(e)}")

    def on_save_finished(self, success):
        if success:
            self.accept()
        else:
            QMessageBox.warning(self, "错误", "保存失败")


def main():
    app = QApplication(sys.argv)

    app.setStyle('Fusion')

    window = StudentManagementSystem()
    window.show()

    sys.exit(app.exec_())


if __name__ == '__main__':
    main()