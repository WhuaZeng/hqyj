"""
集合有三种集 =>
    并集 => | , union
    交集 => & , intersection
    差集 => -,difference
"""
a_set = set([1,2,3,4,5,6])
b_set = set([3,4,5,6,7,8])
print(a_set)
print(b_set)

# 求他们的并集 => | union
print(a_set | b_set)
print(a_set.union(b_set))

# 求他们的交集
print(a_set & b_set)
print(a_set.intersection(b_set))

# 求他们的差集
print(a_set - b_set)
print(b_set.difference(a_set))

