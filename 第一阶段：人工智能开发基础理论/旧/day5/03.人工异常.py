"""
我们程序员强制报错 => 逻辑有问题
raise ValueError("错误提示")
"""
age = 9999
if age > 100 or age < 0:
    raise ValueError("非法的年龄")
else:
    print("合法年龄")

print("程序结束")