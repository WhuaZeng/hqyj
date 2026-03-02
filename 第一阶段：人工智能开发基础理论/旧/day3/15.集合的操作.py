"""
对集合进行增删改查
    集合名.add(元素) => 往集合当中添加一个元素
    集合名.remove(元素) => 往集合当中删除一个元素
    使用forin来遍历集合
    集合名.clear() => 清除集合里面的所有元素
    del 集合名 => 删除整个集合
"""
s = {1,2,3,4,5,6,7,8,9}
# 添加一个元素
s.add("文渊")
print(s)

# 删除一个元素
s.remove(1)
print(s)

# 使用forin来遍历这个集合
for index,item in enumerate(s):
    print(index,item)

# 删除集合里面的元素
s.clear()
print(s)

# 删除整个集合
del s
print(s)