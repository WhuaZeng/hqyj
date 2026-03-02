"""
== -> 判断是等号两边的内容是否相等
is -> 判断的两边的地址是否相等
"""
a = 10
b = 10
print(a,id(a))
print(b,id(b))
print(a == b)
print(a is b)

o1 = {"age":18}
o2 = {"age":18}
print(o1,id(o1))
print(o2,id(o2))
print(o1 == o2)
print(o1 is o2)