"""
函数的参数 =>
    1. 位置传参
    2. 关键词传参
    3. 默认参数
    4. 不定长参数
"""
# 位置传参
def fn1(name,age,gender):
    print(name,age,gender)

fn1("张三",18,"男")

# 关键词传参
def fn2(name,age,gender):
    print(name,age,gender)

fn2(age=18,gender="男",name="文渊")


# 默认参数
"""
默认值参数,在参数当中的最后面赋值
    你调用函数的时候,传值了,那么就使用你的
    调用函数的时候,没有传值,那么就使用默认的
"""
def fn3(name,age=12,gender="男"):
    print(name, age, gender)

fn3("张三",18,'女')


"""
不定长传参
    不定长传参也叫做可变参数,我们调用函数的时候,我们不需要
    传递多个参数,当然也适用于不传参
注意: * => 表示接收的是一个元组
     ** => 表示接收的是字典
"""
def fn4(*args):
    print(args) # 是一个元组 (1,2,3,"文渊")

fn4(1,2,3,'文渊')
print("----------")
def fn5(**args):
    print(args,type(args)) # 是一个字典 {name:"张三",age:18}

fn5(name="张三",age=18)