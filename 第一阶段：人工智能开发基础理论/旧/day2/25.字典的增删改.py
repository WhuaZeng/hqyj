"""
字典里面存储的是 key:value 值的形式,在获取字典里面的元素的时候,是通过key来获取value
字典里面的内容是可以被修改的,也可以通过key来修改字典里面的value
删除字典里面元素,也可以通过key来进行删除 => del 字典名[key]
删除整个字典 => del 字典名
"""
info = {
    "username":"张三",
    "age":18,
    "gender":"男"
}
# 获取字典里面的内容,通过key值来获取value的值
print("info的姓名 => ", info["username"])
print("info的年龄 => ", info["age"])
print("info的性别 => ", info["gender"])

# 修改字典里面的内容,通过key来进行修改value
info["username"] = "李四"
info["age"] = 82
info["gender"] = "女"
print(info)

# 删除字典里面的元素
del info["age"]
print(info)

# 删除整个字典
del info
print(info)
