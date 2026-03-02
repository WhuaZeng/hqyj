"""
解包就是将一组数据给拆开,然后分给其他人
"""
# 最简单的解包
x,y = 20,30
y,x = x,y
print(x,y)

# 元组解包
a,b,c = (10,20,30)
print(a)
print(b)
print(c)


# 列表解包
x,y,z = [1,2,3]
print(x,y,z)

# 字符串解包
a,b,c = "abc"
print(a,b,c)

# 扩展解包 => python 3+
# a,*b,c = [1,2,3,4,4,5,6,67,7,8,9]
a,*b,c = "abcedfg"
print(a)
print(b)
print(c)
# 扩展解包的忽略某一个元素
a,*_ = [1,2,3,"文渊"]
print(a)
print(*_)

# 字典解包
keys = {'a':1,'b':2,'c':3}
x,y,z = keys
print(x)
print(y)
print(z)
# 键值对解包
data_dict = {'a':1,'b':2,'c':3}
for key,value in data_dict.items():
    print(key,value)


# 位置传参解包
def fun(a,b,c):
    print(a,"-",b,"-",c)
args = [1,2,3]
fun(*args) # *args => 1,2,3

print("关键字传参解包")
# 关键词传参解包
def func(a,b,c):
    print(a,b,c)
keywords = {'a':1,'b':2,'c':3}
func(**keywords) # {'a':1,'b':2,'c':3} => a=1,b=2,c=3

print("嵌套解包")
# 嵌套解包
# a,(b,c),d = [1,[2,3],4]
a,[b,c],d = [1,[2,3],4]
print(a)
print(b)
print(c)
print(d)
