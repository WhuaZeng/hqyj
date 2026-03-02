"""
for循环的遍历属性
    1. 普通的for循环
    2. enumerate 获取下标
    3. start 修改下标
"""
fruits = ["🍎","🍇","🍌"]
# 普通遍历
for item in fruits:
    print(item)

# 获取下标
for index,item in enumerate(fruits):
    print(index,item)

# 获取到的下标默认是从0开始的,我们可以利用一个属性 start 来修改起始下标
for index,item in enumerate(fruits,start=99):
    print(index,item)