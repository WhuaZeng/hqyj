"""
元组推导式和列表推导式用法一样
"""
t1 = (x for x in range(1,10) if x % 2 == 0)
print(tuple(t1))