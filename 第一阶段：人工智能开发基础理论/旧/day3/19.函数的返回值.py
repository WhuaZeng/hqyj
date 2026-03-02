"""
在定义函数的过程当中,如果函数体里面有return =>
    1. python里面的函数可以返回多个值
    2. 函数体里面的return,终止当前函数
        在函数体里面,如果代码碰到了return,那么代码就不往后面走了
        函数就停止运行了,后面的代码就不运行
    3. 函数体当中的return,不管你写不写,他都存在
        如果你写了return,那么就使用你的return
        如果没有写return,那么默认在函数的最后面有一个隐藏的return None
"""
def fn():
    print("我是函数体")
    # return "你好","我好","大家好,才是真的好"
    # print("神色")   因为代码运行到了return,那么就直接返回了,

    # return 有一个隐藏的return None

# res1,res2,res3 = fn()
# print("-----")
# print(res1,res2,res3)
res = fn()
print("--------")
print(res)