"""
下标(索引),指的就是从0开始的一个数字对应一串序列数据的顺序
1. 可以根据字符串的下标来获取元素,但是不能根据字符串的下标来修改元素
2. 因为字符串也是一个序列数据,所以使用for循环
"""
str1 = "Hello World"
#       01234567890
# 可以根据字符串的下标来获取元素
print(str1[0])
print(str1[1])
print(str1[2])
print(str1[3])
print(str1[8])
print(str1[9])
print(str1[10])
# print(str1[11])

# 但是不能根据字符串的下标来修改元素
# str1[1] = "文渊"
# print(str1)


# 因为是一串序列数据,可以是使用for循环遍历
for i in str1:
    print(i)