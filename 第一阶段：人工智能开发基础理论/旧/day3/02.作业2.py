"""
编写一个字符串分析程序，可以：
- 计算字符串长度
- 统计各字符出现次数
- 反转字符串
"""
s = "abcdab"
# # 第一个 => 计算字符串的长度
# print(len(s))
#
#
# # 第二个 => 反转字符串
# # print(s[::-1])
#
# # 将字符串转换成列表
# l = list(s)
# # print(l)
# # 因为列表是可以反转了
# l.reverse()
# print(l)
# # 再将列表转换成字符串
# str1 = ""
# for i in l:
#     # print(i)
#     str1 += i # str1 = str1 + i
#
# print(str1)


# 3. 统计各字符出现次数
"""
s = "abcdab"
1. 遍历字符串,标记新的字符
    当前字符            前面是否有出现过        是否统计
    a                   否                   统计
    b                   否                   统计
    c                   否                   统计
    d                   否                   统计
    a                   是                   不需要
    b                   是                   不需要
    得到了abcd,然后遍历整个s字符串,计算出现的次数
字符      统计方法                        结果
a        abcdab => 找到a的位置 0,4        a:2
b        abcdab => 找到b的位置 1,5        b:2
c        abcdab => 找到c的位置 2          c:1
d        abcdab => 找到d的位置 3          d:12
"""
# 定义一个遍历 diff,存储的不同的(去重复的)字符串
diff = ""
# 遍历s这个字符串
for char in s: # abcdab
    # print(char)
    # 打标记 => 目的: 就是为了找出s字符串里面不重复的
    # 假设当前字符是新的(没有出现过),给标记
    is_new = True
    # 再循环 diff,判断是否已经出现过了
    # char => a b c d a b
    # diff =>
    for exist in diff: #
        if exist == char:
            # 做一个重复标记,说明已经存在了
            is_new = False # 标记重复,不要往diff里面添加了
            break
    if is_new:
        diff += char

# print(diff)
# print(s)
"""
diff => abcd
s    => abcdab
循环 diff
    第一次 a 
        循环s => a b c d a b
            a = 2
    第二次 b 
        循环s => a b c d a b
            b = 2
    第三次 c 
        循环s => a b c d a b
            c = 1
    第四次 d 
        循环s => a b c d a b
            d = 1
    a:2,b:2,c:1,d:1
"""
for char in diff:
    # 定义一个变量,count,用于统计出现的重复的个数
    count = 0
    for orig in s:
        # print(char,orig)
        if orig == char:
            count += 1
    print(f"字符:{char}~~出现的次数是{count}")