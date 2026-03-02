"""
当我们定义一个变量的时候,并且给变量赋值的时候,
根据这个变量的值的不同,变量的数据类型也是不一样的
我们可以通过一个叫做 type() 来检测变量的值的数据类型
"""
a = 10
b = 20.1
c = "文渊"
d = '10.5'
e = True
f = False
g = None
print(a,type(a)) # a 是整数 => int
print(b,type(b)) # b 是小鼠 => float
print(c,type(c)) # c 是字符串 => str
print(d,type(d)) # d 是字符串 => str
print(e,type(e)) # e 是布尔 => bool
print(f,type(f)) # f 是布尔 => bool
print(g,type(g)) # g 是 NoneType