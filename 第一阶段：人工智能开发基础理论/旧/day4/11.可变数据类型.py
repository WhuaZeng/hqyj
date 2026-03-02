"""
可变数据类型 => id 来获取地址
结论 =>
    list,dict,set
"""
# 列表
list1 = [1,2,3]
list2 = [1,2,3]
print(list1,id(list2))
print(list2,id(list2))

# 字典
d1 = {"a":1}
d2 = {"a":1}
print(d1,id(d1))
print(d2,id(d2))

# 集合
s1 = {1,2}
s2 = {1,2}
print(s1,id(s1))
print(s2,id(s2))
