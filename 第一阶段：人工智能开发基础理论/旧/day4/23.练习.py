"""
万事万物皆对象 => 所有的一切都是对象
我们接触的代码都是对象
比如: list,set....他们都是对象
"""
# list
# l1 = [1, 2, 3, 4, 5, 6, 7]
# l1.append("张三")
# print(l1)


# 手写一个我们自己的append方法
class MyList:
    def __init__(self):
        self.items = [] # 我们做的是列表的添加
    def append(self,*item):
        print(item)
        for i in item:
            self.items += [i]
    # 返回的是输出实例化对象
    def __str__(self):
        # 当直接输出实例化对象的时候,返回将列表转换成的字符串
        print("就是一个输出实例化对象的方法 => ",self.items)
        return str(self.items)


mylist = MyList()
mylist.append(1,2,3,4,5,6)
mylist.append("我是")
mylist.append("一个")
mylist.append("小小的石头")
mylist.append(True)
print(mylist)