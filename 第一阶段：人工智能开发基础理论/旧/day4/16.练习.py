_self = "无所谓"
class Dog(object):
    def __init__(self,name):
        self.name = name
        global _self
        _self = self
    def eat(self):
        print(self.name+"正在吃饭...")

dog1 = Dog("阿黄")
print(id(_self),id(dog1))
dog2 = Dog("阿兰")
print(id(_self),id(dog2))
dog3 = Dog("啊绿")
print(id(_self),id(dog3))
print(dog1 is _self)    # False
print(dog2 is _self)    # False
print(dog3 is _self)    # True