"""
当我们创建好一个类之后,这个类默认继承的是object
    默认 => 可以不用写
"""
class Animal: # 默认继承是不需要写的
   pass

class Dog(Animal): # 手动继承,需要写
    pass


a = Animal()