"""
利用循环来求 5~50 之间的偶数和
求和 =>
    sum = 0
初始化条件 =>
    index = 5
循环条件 =>
    index <= 50
循环体 =>
    5~50的循环
    判断偶数
    对偶数进行求和
迭代条件
    index += 1
"""
sum = 0
index = 5
while index <= 50:
    # 执行循环体
    # print(index)
    # 获取index里面的所有偶数
    if index % 2 == 0:
        # print(index)
        sum += index
    index += 1

print("和为",sum)
print("程序结束")