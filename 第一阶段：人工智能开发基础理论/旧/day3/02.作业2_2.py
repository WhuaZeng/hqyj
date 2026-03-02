"""
我们可以使用python里面专门迭代统计出现字符的统计语法 collections
"""
from collections import Counter
s1 = "abcdab" # 字符串
s2 = ['a','b','c','d','a','b']
count1 = Counter(s1)
count2 = Counter(s2)
# print(count1)
# 转换成字典
print(dict(count1))
print(dict(count2))
# print(list(count1))
# print(list(count2))
# print(tuple(count1))
# print(tuple(count2))