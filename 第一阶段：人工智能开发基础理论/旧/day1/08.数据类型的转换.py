"""
将其他的数据类型转换成整数类型 => int(变量名)
将其他的数据类型转换成小数类型 => float(变量名)
将其他的数据类型转换成字符串类型 => str(变量名)
将其他的数据类型转换成布尔类型 => bool(变量名)
"""
a = -1
b = 20.1
c = "文渊"
d = '20.1'
e = True
f = False
g = None
# 将a转换成float类型
a1 = float(a)
print(a,a1)
print(type(a),type(a1))

# 将a 转换成字符串类型
a2 = str(a)
print(a,a2)
print(type(a),type(a2))

# 将a 转换成布尔类型
# 规则: 将一个非0的数字转换成bool类型,结果True,如果是0,那么转换结果是False
a3 = bool(a)
print(a,a3)
print(type(a),type(a3))