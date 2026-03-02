import json # JSON字符串和字典相互转换使用的
# 创建一个JSON字符串
data_json = '{"name": "曾兵", "gender": "女", "age": 99}'
print(data_json,type(data_json))

data_dict = json.loads(data_json)
print(data_dict,type(data_dict))