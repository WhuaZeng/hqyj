import json
# 按照ctrl+鼠标左键
with open('dict.json','r',encoding='utf-8') as f:
    data_dict = json.load(f)

    print(data_dict,type(data_dict))