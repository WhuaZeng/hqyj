"""
列表推导式其实就是for循环的一种简化方式
语法 =>
    [返回数据 for item in 列表 if 数据加工]
    得到的结果也是一个列表
"""
list1 = [1,3,5,7,9,2,4,6,8]
list2 = []
for item in list1:
    # print(item)
    if item % 2 == 0:
        # print(item)
        list2.append(item)
print(list2)

# 可以使用列表推导式来进行实现
# result = [item for item in list1]
# print(result)

result = [item for item in list1 if item % 2 == 0]
print(result)