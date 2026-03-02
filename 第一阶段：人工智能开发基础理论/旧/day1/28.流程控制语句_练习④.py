"""
看代码分析结果 => 注意: 禁止运行
"""
index = 1
while index < 4:
    print(f"小刘跑了第{index}圈")
    index += 1
    while index == 3:
        print("受伤了,送往医院")
        # break
        continue

print("程序结束...")