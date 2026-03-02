"""
因为我们昨天讲过 字典的key是唯一的,所以再去重的时候,我们可以利用字典的key来去重
{
    key:value   # key具有唯一性
}
统计 => abcdab
    我们可以循环这个字符串,然后将每一个字符串当中字典的key来进行存储
        第一次 a,字典 = {a:1}
        第二次 b,字典 = {a:1,b:1}
        第三次 c,字典 = {a:1,b:1,c:1}
        第四次 d,字典 = {a:1,b:1,c:1,d:1}
        第五次 a,字典 = {a:2,b:1,c:1,d:1}
        第六次 b,字典 = {a:2,b:2,c:1,d:1}
"""
s = "abcdab"
# 定义一个空的字典,用来统计字符串的结果的
char_count = {}

for char in s:
    # print(char)
    # 判断循环出来的char在字符串里面是否有
    # 第一次出现 => value = 1
    # 第二次往后 => value += 1
    if char in char_count:
        # value的增删改 是不是都通过key来
        char_count[char] += 1
    else:
        char_count[char] = 1

print(char_count)