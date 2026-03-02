"""
位置传参
"""
def fn1(a,b):
    return a + b
res1 = fn1(1,2)
print(res1)

# lambda表达式
fn1 = lambda a,b:a+b
res1 = fn1(1,2)
print(res1)


"""
默认值传参
"""
fn2 = lambda a,b,c="小文":a+b+c
res2 = fn2("问问","111")
print(res2)


"""
带有*号的参数lambda表达式
"""
fn3 = lambda *args:args
res3 = fn3(1,2,3,4,5,6)
print(res3)


"""
带有**号的lambda表达式
"""
fn4 = lambda **kwargs:kwargs
res4 = fn4(name="张三",age=18,gender="男")
print(res4)