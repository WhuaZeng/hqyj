# for i in range(5):
#     print("*",end=" ")
# print()
#
# for i in range(5):
#     print("*",end=" ")
# print()
#
# for i in range(5):
#     print("*",end=" ")
# print()
#
# for i in range(5):
#     print("*",end=" ")
# print()

# 有规律的重复的代码
"""
1 2 3 4 5
* * * * *       第一行
* * * * *       第二行
* * * * *       第三行
* * * * *       第四行

"""
for j in range(6): # 外循环循环四次,有四行,表示外循环可以控制行
    for i in range(8):  # 内循环循环五次,有五列,表示内循环可以控制列
        print("*",end=" ")
    print()



