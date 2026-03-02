"""
continue在循环当中,如果代码碰到了continue,那么就停止本次循环
继续下一次循环
"""
# 小刘不听话,让他在操场跑圈子,跑4圈,跑到第三圈的时候,受伤了,涂点药
# 然后继续跑
index = 0
while index < 4:
    index += 1
    # 当小刘跑到第三圈的时候,受伤了,涂点药,然后继续跑
    if index == 3:
        continue    # 后面的代码不走了
    print(f"小刘跑了第{index}圈")

print('程序结束')