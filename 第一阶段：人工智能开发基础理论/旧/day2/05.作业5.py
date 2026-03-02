a = 10
b = 20
# 方式一
# a,b = b,a
# print(a,b)

# 方式二 => 利用临时变量来做交换值思想
temp = a # temp = 10
a = b # a = 20
b = temp # 10
print(a,b)