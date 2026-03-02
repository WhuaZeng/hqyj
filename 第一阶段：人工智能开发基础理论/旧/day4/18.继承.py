"""
基础就是子类将父类里面的内容给继承一份下来,给自己使用
"""
class Animal(object): # 万事万物皆对象,所以的类都要继承这个对象
    def __init__(self, name, age, gender):
        self.name = name
        self.age = age
        self.gender = gender
    def eat(self):
        print(self.name+"正在吃东西....")

class Dog(Animal):
    # def __init__(self,name,age,gender):
    #     self.name = name
    #     self.age = age
    #     self.gender = gender
    # def eat(self):
    #     print(self.name+"正在吃东西....")
    def jump(self):
        print("狗跳....")

class Chicken(Animal):
    # def __init__(self,name,age,gender):
    #     self.name = name
    #     self.age = age
    #     self.gender = gender
    # def eat(self):
    #     print(self.name+"正在吃东西....")
    def fly(self):
        print("鸡飞...")

dog = Dog("阿黄",4,"雄")
chicken = Chicken("咯咯咯",1,"雄")
dog.eat()
dog.jump()