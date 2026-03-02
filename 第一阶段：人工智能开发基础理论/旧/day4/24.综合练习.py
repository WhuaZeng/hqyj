"""
利用面向对象来编写学生管理系统
属性 =>  init =>
    存储学生信息 => students = {}
方法 =>
    运行管理系统的 => run方法
        执行 => 增删改查
"""
class Students:
    def __init__(self):
        # 存储学生信息的
        self.students = {}
    def run(self):
        while True:
            # 打印这个系统的菜单信息
            print("\n=====学生管理系统")
            print("输入 1 => 添加学生信息")
            print("输入 2 => 删除学生信息")
            print("输入 3 => 修改学生信息")
            print("输入 4 => 查询学生信息")
            print("输入 5 => 所有学生信息")
            print("输入 6 => 退出学生信息")
            print("输入其他 => 提示操作有误")
            # 获取用户的输入
            choice = input("请输入 1~6 之间的数字")
            if choice == '1':
                print("-----添加学生信息-----")
                # 调用add_student
                self.add_student()
            elif choice == '2':
                print("-----删除学生信息-----")
                self.del_student()
            elif choice == '3':
                print("-----修改学生信息-----")
                self.updata_student()
            elif choice == '4':
                print("-----查询学生信息-----")
                self.query_student()
            elif choice == '5':
                print("-----所有学生信息-----")
                self.queryall_student()
            elif choice == '6':
                print("-----退出学生信息-----")
                break
            else:
                print("-----操作有误,请重新输入-----")

    # 添加学生信息
    def add_student(self):
        name = input("请输入学生的姓名")
        if name in self.students:
            print(f"学生{name}已经存在了,不需要重复添加")
        else:
            score = float(input("请输入学生的成绩"))
            self.students[name] = score
            print(f"当前学生{name},成绩{score},已经添加成功了")
    # 删除学生信息
    def del_student(self):
        name = input("请输入你要删除的学生信息")
        if name in self.students:
            del self.students[name]
            print(f"当前学生{name},已经删除成功了")
        else:
            print(f"当前学生{name}不存在")
    # 修改学生信息
    def updata_student(self):
        name = input("请输入你要修改的学生姓名")
        if name in self.students:
            score = float(input(f"请输入你要修改的学生{name}对应的分数"))
            self.students[name] = score
        else:
            print(f"当前学生{name}不存在")
    # 查询学生信息
    def query_student(self):
        name = input("请输入你要查询的学生姓名")
        if name in self.students:
            print(f"当前这个学生{name}的成绩是 => 分数{self.students[name]}")
        else:
            print(f"当前学生{name}不存在")
    def queryall_student(self):
        for key,value in self.students.items():
            print(f"学生姓名:{key}~~分数:{value}")


# 创建实例化对象
student = Students()
student.run()
print("程序结束")