"""
利用循环来求1~50之间的和
求和 =>
    sum = 0
初始化条件 =>
    index = 1
循环条件 =>
    index <= 50
迭代条件 =>
    index += 1    =>  index = index + 1
循环体 =>
    输出1~50
    对1~50求和
"""
sum = 0
index = 1
while index <= 50:
    # print(index) # 1~50  => 累加
    sum += index   # sum = sum + index
    index += 1

print(sum)
print("程序结束")