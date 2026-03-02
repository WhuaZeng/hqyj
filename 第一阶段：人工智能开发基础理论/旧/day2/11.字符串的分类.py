"""
字符串的分类 =>
    1. 普通字符串 => "张三"
    2. 纯数字字符串 => "12345678"
    3. 模板字符串 => 我们可以使用 三个双引号或者 三个单引号引用起来
    4. JSON字符串 => 轻量级的数据交换格式
    5. 查询字符串 => 了解
"""
# 1. 普通字符串
s1 = "张三"
print(s1,type(s1))

# 2. 纯数字字符串
s2 = "12345678"
print(s2,type(s2))

# 3. 模板字符串 => """ """ 或者 ''' ''' , 可以换行显示
s3 = """
我是文渊
性别男
"""
s4 = '''
我是文渊
年龄18
'''
print(s3,type(s3),s4,type(s4))

# 4. JSON字符串 => JSON字符串存储的数据格式 -> key:value(键值对)
# name是key,键        张三是value,值
# age 是key,键        18 是value,值
# gender 是key,键     男  是value,值
s5 = "{'name':'张三','age':18,'gender':'男'}"
print(s5,type(s5))


# 5. 查询字符串 => 了解
s6 = "username=wenyuan&password=123456"
print(s6,type(s6))
