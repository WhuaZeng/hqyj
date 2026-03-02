"""
字典也是一种数据类型,但是字典里面存储的数据 key_value 的形式
    就可以和json字符串进行转换
字符串的是用 {} 来表示的
创建字符串 = {
    key:value
}
"""
info1 = {
    "username":"张三",
    "age":18,
    "gender":"男"
}
print(info1)
print(type(info1))

# 创建一个JSON字符串
info2 = "{'username': '张三', 'age': 18, 'gender': '男'}"
print(info2)
print(type(info2))