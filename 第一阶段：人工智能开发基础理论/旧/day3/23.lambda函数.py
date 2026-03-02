"""
lambda函数 => 他的本质就是一个匿名函数,所谓的匿名函数就是没有名字的函数
    如果说一个函数只有一个返回值,并且只有一句代码,那么就可以使用lambda
    函数进行简化
简化 =>
    1. 将def关键字省略不写,使用lambda进行替换
    2. 函数名也省略不写,使用变量名来进行接收
    3. 函数的参数()也省略不写,包括返回值return也省略不写
"""
# 普通函数
def fn():
    return "你好"
res = fn()
print(res)


# 使用lambda来进行简化
fn = lambda:"你好"
res = fn()
print(res)