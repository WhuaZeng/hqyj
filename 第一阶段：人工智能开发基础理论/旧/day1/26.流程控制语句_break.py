"""
break 就是在循环当中,如果代码碰到了break,那么就停止当前循环
"""
# 小刘不听话,让他在操场跑圈子,跑4圈
# 当小刘跑到第三圈的时候,受伤了,送到医院,后面不能跑了
index = 1
while index <= 4:
    # 当小刘跑第3圈的时候,受伤了
    if index == 3:
        break
    print(f"小刘跑了第{index}圈")
    index+=1

print("程序结束")