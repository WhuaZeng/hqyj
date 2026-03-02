"""
重写 => 当子类将父类里面的内容继承一份下来了,但是
    不满足子类的要求,那么子类就可以将他重写一份
"""
class Animal:
    def __init__(self,name):
        self.name = name
    # 当我们之前不知道他是某一个具体的动物的时候,那么可以说吃..
    def eat(self):
        print(self.name + "正在吃...")

class Dog(Animal):
    # 现在我们知道了具体的动物是狗,狗吃狗粮..那么父类的方法就不满足子类的要求
    # 重写
    def eat(self):
        print(self.name + "吃狗粮")

class Chicken(Animal):
    def eat(self):
        print(self.name + "吃米..")

dog = Dog("阿黄")
dog.eat()

chicken = Chicken("咯咯咯")
chicken.eat()