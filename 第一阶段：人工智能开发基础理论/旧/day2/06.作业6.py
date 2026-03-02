"""
1. 先判断范围,范围应该在 1~7 之间
2. 再根据范围里面的数字输出星期几
"""
day_num = int(input("请输入一个 1-7 之间的数字"))
if 1 <= day_num <= 7:
    if day_num == 1:
        print("星期一 => 工作日")
    elif day_num == 2:
        print("星期二 => 工作日")
    elif day_num == 3:
        print("星期三 => 工作日")
    elif day_num == 4:
        print("星期四 => 工作日")
    elif day_num == 5:
        print("星期五 => 工作日")
    elif day_num == 6:
        print("星期六 => 周末")
    else:
        print("星期天 => 周末")
else:
    print("数据不合法")