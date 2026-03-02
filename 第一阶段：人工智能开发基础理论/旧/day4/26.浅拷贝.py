"""
浅拷贝 => 只拷贝一层
"""
l1 = [[1,2,3],[4,5,6]] # 这个列表有两层
# 这个不是拷贝,这个只是将l1里面的地址复制一份,然后给l2
# l2 = l1
# print(l1 == l2)
# print(l1 is l2)

# 浅拷贝
l2 = l1.copy()
print(l1,l2)
print(l1 == l2)
print(l1 is l2) # 地址肯定不一样

# print(l1[1])
# l1[1] = "甜甜"
# print(l1,l2)
# print(l1 == l2)
# print(l1 is l2) # 地址肯定不一样

# print(l1[0][1])
l1[0][1] = "文渊"
print(l1,l2)
print(l1 == l2)
print(l1 is l2) # 地址肯定不一样
