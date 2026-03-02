"""
迭代器有两个属性
    iter => 内置方法,迭代器自己,对象是 `__iter__()`
    next() => 内置方法,下一个,对象是 `__next()__`
"""
fruits = ["🍎","🍌","🍇"]
# 获取迭代器
fruit_ter = iter(fruits)
# 从迭代器里面一个一个的将水果取出来
print(next(fruit_ter))
print(next(fruit_ter))
print(next(fruit_ter))
print(next(fruit_ter)) # 没有了,就会报错 => StopIteration