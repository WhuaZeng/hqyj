"""
输入函数 => input
    在控制台当中,接收我们用输入的内容
特点:
    1. 获取到input得到的结果一定是字符串类型
    2. 阻止代码往后面运行
"""
print("开始")
name = input("请输入您的名字")
age = int(input("请输入您的年龄"))
print(name,age)
print(type(name),type(age))
print("结束")