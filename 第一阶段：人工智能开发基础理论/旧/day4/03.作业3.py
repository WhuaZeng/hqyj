"""
创建一个字典`student = {"name": "张三", "age": 20, "grade": "A"}`，编写代码实现：
- 添加一个新键值对"city": "长沙"
- 修改"age"的值为21
- 删除"grade"键
"""
student = {"name": "张三", "age": 20, "grade": "A"}
# 添加一个新键值对"city": "长沙",有则修改,无则添加
student["city"] = "长沙"
# 修改"age"的值为21
student["age"] = 21
# 删除"grade"键
del student["grade"]

print(student)