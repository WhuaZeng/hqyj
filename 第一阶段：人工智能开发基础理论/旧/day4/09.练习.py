# 基本数据类型 -> 存储就是值
# int,float,bool,字符串
a = 10
b = a
a = 20
print(a)
print(b)

# 引用数据类型 -> 存储的是地址
# 除了基本数据类型,其他的都是引用(复杂)类型
print("----------")
x = {"name":"张三"}
y = x
y["name"] = "李四"
print(x)
print(y)