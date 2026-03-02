"""
super关键字 => 就是子类调用父类的属性和方法
"""
class Animal:
    def __init__(self,name,age):
        self.name = name
        self.age = age
class Dog(Animal):
    # 这个name和age这个属性父类一句有了,那么可以使用父类
    def __init__(self,name,age,gender,xxxx):
        self.gender = gender
        self.xxxx = xxxx
        # 我们可以使用super来调用父类的,少写name,age
        super().__init__(name,age)
dog = Dog("旺财",18,'雄',"无所谓")
print(dog.name)
print(dog.age)
print(dog.gender)
print(dog.xxxx)