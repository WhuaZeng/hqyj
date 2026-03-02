# 输入两个数字
num1 = float(input("请输入第一个数字"))
num2 = float(input("请输入第二个数字"))
if num1 > num2:
    print(num1)
elif num2 > num1:
    print(num2)
else:
    print("两数相等")