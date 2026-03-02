"""
面向对象 => 万事万物皆对象
    - 属性 => 名词 => 鼻子,眼睛,耳朵....
    - 行为 => 动词 => 某一个物体能做的事情, 吃饭,说话...
类和对象
    - 类是一类事务的统称,比如: 人,电脑,苹果...
    - 对象是一类事务当中具体的体现,比如: 张三,我正在使用的这台电脑,张三正在吃的苹果
类的语法
    class => 定义类的关键字
    类名 => 建议使用大驼峰命名 => UserName
    def __init__ => 定义类当中的属性
    def 方法名() => 行为,本质就是一个函数
"""
# 定义了一个人的类,人是一类的事务的统称
class Person(object):
    # 人有那些属性 =>
    def __init__(self,name,age,gender):
        self.name = name
        self.age = age
        self.gender = gender
    def eat(self):
        print("人能够吃饭")

# 表示真正存在的具体的体现
zhangsan = Person("张三",18,"男")
# 获取张三的属性
print(zhangsan.name)
print(zhangsan.age)
print(zhangsan.gender)
print("--------------")
# 张三的行为
zhangsan.eat()