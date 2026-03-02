import json  # 导包 用于JSON字符串和字典的相互转换
# 定义一个字典
data_dict = {
    "username":"张三",
    "age":18,
    "gender":"男"
}
# 字典转换成JSON字符串的语法 => json.dumps
# data_json = json.dumps(data_dict)

# 会出现中文乱码 => ascii
data_json = json.dumps(data_dict,ensure_ascii=False)
print(data_json)