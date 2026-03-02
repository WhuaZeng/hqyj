"""
call方法 => 当一个类的实例化对象被调用,那么就会自动的触发一个call的执行
"""
class Dog(object):
    def __init__(self,name):
        self.name = name
    def eat(self):
        print(self.name + "正在吃...")
    def __call__(self, args):
        print("call方法被调用了....")
        print(args)
        return "~~~~"

dog = Dog("阿黄")
# print(dog.name)
# dog.eat()

# 实例化对象被调用
res = dog("你号")
print(res)