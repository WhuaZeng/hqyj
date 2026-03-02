"""
字典的keys和values 可以获取到字典的所有key值和所有value
"""
data_dict = {"name":"张三","age":18}

# 获取字典的所有key值
keys = data_dict.keys()
# print(keys)
for key in keys:
    print(key)

print("+++++++++++")
values = data_dict.values()
# print(values)
for value in values:
    print(value)