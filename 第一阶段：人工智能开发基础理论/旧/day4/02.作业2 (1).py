"""
编写函数接受两个列表参数，返回：
- 两个列表的交集（两个列表中都存在的元素）
- 两个列表的并集（两个列表中所有不重复的元素）
"""
def list_fn(list1,list2):
    # 将传入的list转换成集合
    set1 = set(list1)
    set2 = set(list2)
    # 求交集
    inter = list(set1 & set2)
    # 求并集
    union = list(set1 | set2)
    # 可以返回多个,返回的数据类型的是元组
    return inter,union
list1 = [1,2,3,4,5,6,7]
list2 = [3,4,5,6,7,8,9]
res = list_fn(list1,list2)
print(res)

