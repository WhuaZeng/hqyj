"""
三元运算符 (三目运算符) =>
语法 =>
    boo为true就执行这里 if bool else bool为false就执行这里
"""
a = 10
b = 20
# 方式一
# c = a if a < b else b
# print(c)

# 方式二
c = a+b if a > b else a-b
print(c)