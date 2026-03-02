"""
常见的四种输出语句:
    1. 普通输出,可以多个输出
    2. 格式化输出 =>
        %s => 格式化字符串
        %d => 格式化数字
    3. format表达式
    4. f 表达式
"""
# 普通输出
print("我是文渊,今年18岁,性别男,爱好女")

name = "文渊"
age = 18
gender = '男'
sex = '女'

# 格式化输出 %s 字符串,  %d 数字
# 数据类型的转换 => 将数值转换成字符串 可以的,将非数字字符串转换成不可以
print("我是%s,今年%d岁,性别%s,爱好%s" % (name, age, gender, sex))

# format表达式 => 填坑挖坑
print("我是{},今年{}岁,性别{},爱好{}".format(name, age, gender, sex))

# f 表达式
print(f"我是{name},今年{age}岁,性别{gender},爱好{sex}")