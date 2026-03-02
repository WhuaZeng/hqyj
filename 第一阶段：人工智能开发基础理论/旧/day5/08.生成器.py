"""
生成器是一种特殊的迭代器,使用yield关键字来实现的,不需要手动的 __ter__或者 __next__
yield和return关键字非常的相似,都有返回的意思
"""
def numbers(nums):
    for n in nums:
        yield n # return在函数里面会阻止代码往后面运行

res = numbers([1,2,3,4])
print(next(res))
print(next(res))
print(next(res))
print(next(res))