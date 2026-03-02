"""
函数一般可以分为4大类
    1. 无参无返 => 没有参数,没有返回值
    2. 无参有返 => 没有参数,有返回值
    3. 有参无返 => 有参数,没有返回值
    4. 有参有返 => 有参数,有返回值
"""
# 无参无返
def fn1():
    print("你好")

fn1()


# 无参有返
def fn2():
    print("我好")
    return "甜蜜蜜","可以返回","1111","3333"
res = fn2()
print(res)
# res1 ,res2 ,res3,res4 = ("甜蜜蜜","可以返回","1111","3333")
# print(res1,res2,res3,res4)

# 有参无返
def fn3(a,b):
    print(a,b)
    print("有参无返")
fn3(1,2)


# 有参有返
def fn4(a,b,c):
    print("这是一个有参有返的函数")
    return a + b + c

res = fn4(1,2,3)
print(res)
