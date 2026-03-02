"""
1. python关键字由那些?
    我们可以通过 kworkds 的方式来查看python的关键字
        import keyword => 获取到工具包
        keyword.kwlist => 拿到工具包里面查看关键字的
2. 字符串有两种形式
    双引号
    单引号
    比如:    s = "张三说:'你好'"
"""
import keyword
print(keyword.kwlist)
# False = 1
# None = 2
# True = 3