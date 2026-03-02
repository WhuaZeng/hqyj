"""
遍历字典一般有三种方式
    1. 直接遍历字典
    2. 通过items来获取key和value
    3. 通过enumerate获取index,key,value
"""
data_dict = {"name":"张三","age":18}
# 1. 直接遍历字符串
for key in data_dict:
    print(f"{key}~~~{data_dict[key]}")

print("______________")
# 2. 通过items来获取key和value
for key,value in data_dict.items():
    print(f"{key}~~~{value}")

print("++++++++++")
# 3. 通过enumerate来获取下标
for index,(key,value) in enumerate(data_dict.items(),start=2):
    print(f"下标:{index}~{key}~{value}")
