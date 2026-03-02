"""
字符串的属性与方法
    +       拼接字符串
    *       将字符串复制几遍
    upper   将字符串大写
    lower   将字符串小写
    index   找下标,默认找第一个
    split   切割
    strip   去除字符串的两边空格
    count   统计字符出现的次数
    len     统计字符串的长度
"""
# 可以使用 + 号进行拼接字符串
str1 = "   Hello World   "
#       01234567890123456
print(str1 + "文渊")

# 可以使用 * 号将字符串复制几遍
print(str1 * 4)

# upper => 字符串转全部大写
print(str1.upper())

# lower => 字符串全部小写
print(str1.lower())

# split => 切割
print(str1.split("l"))

# index => 找下标
print(str1.index('l'))

# strip => 去除字符串的两边空格
print(str1.strip())

# count => 统计
print(str1.count('l'))

# len => 统计字符串的长度
print(len(str1))