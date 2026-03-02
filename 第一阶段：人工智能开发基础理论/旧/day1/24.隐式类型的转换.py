"""
求50~100之间的奇数和
隐式类型的转换 => 看目的,自动将数据转换成他的目的这个类型
"""
sum = 0
index = 50
while index <= 100:
    # if后面的数据类型是什么类型 ?他的目的(语法) 要求的是bool类型
    # bool的类型转换 非0 => T,0 => F
    if index % 2:
        # print(index)
        sum += index
    index += 1

print(sum)
print("程序结束")