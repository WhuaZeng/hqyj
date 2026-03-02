"""
编写一个函数`sum_dict(d)`，
接受一个字典作为参数，返回字典中所有数值型值的和。
"""
def sum_dict(d:dict) -> float:
    # 数值类型 => int 和 float
    """
    定义一个求和的变量 => total = 0
    遍历这个字典,获取字典里面的value
    使用type来检测数据类型
        如果是int类型或者float类型,那么就统计
    返回统计的结果
    """
    total = 0
    for value in d.values():
        if type(value) == int or type(value) == float:
            total += value
    return total

# 定义一个字典
my_dict = {
    "a":10,
    "b":"张三",
    "c":20.1,
    "d":'hello',
    "e":None,
    "f":True
}
res = sum_dict(my_dict)
print(res)