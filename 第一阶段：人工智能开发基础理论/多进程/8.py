dict1 = {
    "张三": 90,
    "李四": 80,
    "王五": 70
}

print("请输入1,添加学生姓名和成绩：")
print("请输入2，查询学生的成绩：")
print("请输入3，修改学生的成绩：")
print("请输入4，删除学生的信息")
print("请输入5，退出系统：")

while True:

    a = input("请输入：")
    if a == "1":
        name = input("请输入学生姓名：")
        if name in dict1:
            print(f"学生 {name} 已存在！")
            continue
        score = int(input("请输入学生成绩："))
        if 0 <= score <= 100:
            dict1[name] = score
            print(f"学生{name}的分数录入成功")
        else:
            print("录入的分数错误，请重新输入")


    elif a == "2":
        name = input("请输入要查询学生的姓名：")
        if name in dict1:
            score = dict1[name]
            print(f"学生{name}的成绩为{score}.")
        else:
            print(f"学生 {name} 不存在！")


    elif a == "3":
        name = input("请输入要查询学生的姓名：")
        if name in dict1:
            score = int(input("请输入修改的学生成绩："))
            if 0 <= score <= 100:
                dict1[name] = score
                print("修改成功")
            else:
                print("修改的分数错误，请重新输入")
        else:
            print(f"学生 {name} 不存在！")


    elif a == "4":
        name = input("请输入要删除学生的姓名：")
        if name in dict1:
            del dict1[name]
            print(f"学生 {name} 的信息删除成功")
        else:
            print(f"学生 {name} 不存在！")



    elif a == "5":
        print("感谢使用，退出系统！")
        break


    else :
        print("输入错误，请重新输入")

