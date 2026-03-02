"""
self => 指的就是对象自己
类当中的self就是指的是实例化对象
"""
_self = "无所谓"
class Dog(object):
    def __init__(self,name,age,gender):
        self.name = name
        self.age = age
        self.gender = gender
        print("--------")
        print(self)
        print(id(self))
        print("--------")
        global _self
        _self = self
    def eat(self):
        print("狗在吃饭")

# 创建一个对象 => dog 就是实例化对象
dog = Dog("阿黄",4,"雄")
print(dog)
print(id(dog))

print(_self == dog)
print(_self is dog)