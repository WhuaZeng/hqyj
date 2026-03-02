import copy
l1 = [
        [1,2,3],
        [4,5,6,
            [7,8,9]
        ]
] # 这个列表有两层

# 深拷贝
l2 = copy.deepcopy(l1)
# 改动了第一层
# l1[1] = "甜甜"
# print(l1,l2)
# print(l1 == l2)
# print(l1 is l2) # 地址肯定不一样

# l1[0][1] = "文渊"
# print(l1,l2)
# print(l1 == l2)
# print(l1 is l2) # 地址肯定不一样

