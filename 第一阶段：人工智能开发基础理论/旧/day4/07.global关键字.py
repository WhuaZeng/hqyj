"""
global关键字 => 在python当中,将局部变量声明成全局变量
"""
x = 10
def fun():
    global x # global关键字将局部变量修改成全局变量
    x = 5
    print(x)


fun()
print(x)