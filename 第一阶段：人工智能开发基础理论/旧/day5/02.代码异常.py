"""
就是说我们编写代码的时候,容易出现错误
    A. 代码的语法错误
    B. 代码不小心写错了
如果说出现了错误,我们要解决
    解决异常
        try => 有可能出现错误的代码
        except => 出现的错误匹配
        else => 没有出现错误的时候执行这里面的代码
        finally => 不管有没有异常,他都执行
"""
print("程序开始....")
try:
    # num = None  # 空的
    # print(len(num))
    # num = 10 / 0
    # print(num)
    print("你好")
    # a = 10
    # print(a)
except TypeError:
    print("类型错误,None没有层长度")
except ZeroDivisionError:
    print("分母不能为0")
# 异常的老祖宗
except Exception as e:
    print("异常的老祖宗...")
else:
    print("没有报错,执行这里")
finally:
    print("不管有没有错误,他都执行")
print("程序结束....")
