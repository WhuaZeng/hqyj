"""
在编程语言当中,只要我们看到了一个 id => 想到他是唯一的(类似于我们的身份证)
我们可以通过这个id获取唯一的 地址

不可变数据类型 =>
    int,float,str,tuple
"""
# 数值类型
a = 10
b = a
c = 10
d = 10
print(a,id(a))
print(b,id(b))
print(c,id(c))
print(d,id(d))

a = 20
print(a,id(a))


# 字符串类型
s1 = "hello"
s2 = s1
print(s1,id(s1))
print(s2,id(s2))
s3 = 'hello'
print(s3,id(s3))


# 元组 => 元组是一个不可以改变的列表
# 元组是不可变数据类型,但是列表是可变数据类型
# 比如说: 我们每一天都吃饭,那么这个饭其实不可以改变(元组)
# 但是我们每一天的菜(列表)都不相同,综合来说,其实也是可变
t1 = (1,2)
t2 = (1,2)
print(t1,id(t1))
print(t2,id(t2))



