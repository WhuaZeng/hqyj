"""
列表也是一串有序列的数据,下标(索引)也是从0开始的
有下标
    我们就可以利用下标来进行获取元素
    利用下标来修改元素
"""
num_list = [1,3,5,7,9]
#           0 1 2 3 4
# 我们利用列表的下标来获取元素
print(num_list[0])
print(num_list[2])
print(num_list[3])
# print(num_list[5])

# 我们还可以利用下标来进行修改元素
num_list[1] = "文渊"
print(num_list)

# 列表也是一组有序列的数据,可以进行for循环
for item in num_list:
    print(item)