"""
列表的属性和方法
    +                       拼接列表
    *                       复制 n 遍列表
    in 和 not in 的用法      存不存在
    count                   统计列表某一个元素出现的个数
    index                   从列表当中找元素对应的下标
    append                  往列表当中添加元素
    insert(下标,元素)         将元素添加到列表当中指定下标
    extend                  往列表的末尾添加列表
    remove                  删除列表当中的元素
    reverse                 反转列表
    clear                   清除列表的元素
    max,min,len             获取列表当中的最大值,最小值,长度
    sorted()
        sorted(列表)
                对列表进行从小到大的排序
        sorted(列表,reverse=True)
                对列表进行从大到小的排序
"""
# + 号
list1 = [3,1,2,3,4,5,6,'小刘',1,2,3,3]
print(list1 + [1, 2, 3])

# * 号
print(list1 * 3)


# in 和 not in
print(31 in [1,2,3,4,5,6,31])
print(32 in [1,2,3,4,5,6,7])
print(33 not in [31,32,33,34])


# 列表的方法
# count => 统计列表某一个元素出现的个数
print(list1.count(3))

# index => 找下标
print(list1.index('小刘'))

# append => 往列表当中追加元素
list1.append("你号")
print(list1)

# 插入 ,将这个文渊插入到下标为1的位置
list1.insert(1,"文渊",)
print(list1)

# 在列表末尾追加一个列表
list1.extend(["🍎","🍇"])
print(list1)

# 删除元素为1的这个元素
list1.remove("文渊") # 没有返回值
print(list1)

# 反转列表
list1.reverse()
print(list1)


# len => 获取列表的长度
print(len(list1))

# clear => 清除列表的元素
list1.clear()
print(list1)

list2 = [1,3,5,7,9,2,4,6,8]
# max 求列表当中的最大值
print(max(list2))
# min 求列表当中的最小值
print(min(list2))

# 对列表进行排序
# sorted(列表)    =>对列表进行从小到大的排序
# sorted(列表,reverse=True)   # 对列表进程从大到小的排序
res1 = sorted(list2)
res2 = sorted(list2,reverse=True)
print(res1)
print(res2)

