"""
多个if做判断
语法 =>
    if bool1:
        # 当bool1条件为true的时候执行
    elif bool2:
        # 当bool2条件为true的时候执行
    elif bool3:
        # 当bool3条件为true的时候执行
    ...
    else:
        # 当上面所有的bool条件都不成立的时候,那么就执行这里
在多重if语句里面,在elif 后面有一个隐式条件存在,这个条件是与上一个if后面的条件相反
"""
score = int(input("请输入一个分数"))
# 先做一个分数的范围判断,判断分数是否合法
if 0 <= score <= 100:
    """
    如果分数>=90    优秀
    如果分数>=80    良好
    如果分数>=70    中等
    如果分数>=60    及格
    否则 不及格
    """
    if score >= 90:
        print("优秀")
    elif score >= 80:   # 80 <= score < 90
        print("良好")
    elif score >= 70:   # 70 <= score < 80
        print("中等")
    elif score >= 60:   # 60 <= score < 70
        print("及格")
    else:
        print("不及格")
else:
    print("分数异常")

print("程序结束")






