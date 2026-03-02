"""
range(n) => 可以得到一个0~n之间的数字(包头不包尾),比如: range(10)->0~9
range(n,m) => 可以得到一个n~m之间的数字(包头不包尾),比如: range(10,20)->10~19
range(n,m,step) => 可以得到一个n~m之间的数字(包头不包尾),
    数字之间的间距是 step, 比如: range(10,20,3)->10,13,16,19
for循环的本质就是输出一段 有序列的数据,结合的for来实现
"""
# 案例1
res1 = range(10)  # 0~9
for item in res1:
    print(item)

print("+++++++")
# 案例2
res2 = range(1,10) # 1~9
for i in res2:
    print(i)

print("----------")
res3 = range(10,20,3) # 10,13,16,19
for i in res3:
    print(i)