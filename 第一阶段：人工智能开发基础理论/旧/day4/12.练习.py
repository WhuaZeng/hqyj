t1 = (1,2,[3])
t2 = t1
print(t1,id(t1))
print(t2,id(t2))

# 注意:
# t1[2].append("你")
# print(t1,id(t1))
# print(t2,id(t2))

t3 = (1,2,[3])
t4 = t3
print(t3,id(t3))
print(t4,id(t4))