"""
使用字典创建一个简单的学生成绩管理系统，
    可以添加学生姓名和成绩，并能查询、修改和删除记录
1. 定义空的字典 =>
    students = {}
2. 我们定义一个输入
    当输入 1 的时候,表示添加学生
    当输入 2 的时候,表示查询学生
    当输入 3 的时候,表示修改学生
    当输入 4 的时候,表示删除学生
    当输入 5 的时候,退出管理系统
3. 一定死循环
"""
# 存储学生的信息
students = {}
# 定义死循环
while True:
    print("-----------欢迎进入学生管理系统-----------")
    print("输入 1 => 添加学生信息")
    print("输入 2 => 查询学生信息")
    print("输入 3 => 修改学生信息")
    print("输入 4 => 删除学生信息")
    print("输入 5 => 退出管理信息")
    choice = input("请根据上述提示,请输入 1 - 5")
    # 输入的是 1
    if choice == '1':
        print("\n~~~~~~~添加学生信息~~~~~~~\n")
        """
        判断在students里面有没有这个学生的信息
            如果有这个学生的信息,那么表示学生已经存在了
            如果没有这个学生的信息,那么需要添加这个学生信息 => 姓名和成绩
        """
        name = input("请输入学生的姓名")
        if name in students: # 姓名在学生信息里面已经存在了
            print(f"学生{name}已经存在了,不需要重复添加")
        else:
            score = float(input("请输入学生的成绩"))
            # {张三:88,李四:99}
            students[name] = score
            print(f"当前学生{name},成绩{score},已经添加成功")
    elif choice == '2':
        print("\n~~~~~~~查询学生信息~~~~~~~\n")
        """
        需要输入学生的姓名
        判断这个学生在students里面是否存在,
            如果存在,那么获取成绩(获取字典value值)
            如果不存在,当前学生{name}不存在,请检查输入
        """
        name = input("请输入你要查询的学生姓名")
        if name in students:
            print(f"当前这个学生{name}的成绩{students[name]}")
        else:
            print(f"当前学生{name}不存在,请检查输入")
    elif choice == '3':
        print("\n~~~~~~~修改学生信息~~~~~~~\n")
        """
        获取这个学生的姓名
        判断这个学生在系统里面是否存在
            如果存在,那么提示输入新成绩,然后修改成绩
            如果不存在,当前学生{name}不存在,请检查输入
        """
        name = input("请输入需要修改的学生姓名")
        if name in students:
            score = float(input("请输入新的成绩"))
            students[name] = score
        else:
            print(f"当前学生{name}不存在,请检查输入")
    elif choice == '4':
        print("\n~~~~~~~删除学生信息~~~~~~~\n")
        """
        获取这个学生的姓名
        判断这个学生在系统里面是否存在
            如果存在,那么删除这个学生信息
            如果不存在,当前学生{name}不存在,请检查输入
        """
        name = input("请输入你要要删除的学生姓名")
        if name in students:
            del students[name]
        else:
            print(f"当前学生{name}不存在,请检查输入")
    elif choice == '5':
        print("\n~~~~~~~退出管理信息~~~~~~~\n")
        break
    else:
        print("没有这个选项,请输入 1 - 5 之间的数字")

print("程序结束")