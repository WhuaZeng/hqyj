"""
- 输入小明的语文和数学分数,如果语文和数学都超过了80分,那么妈妈奖励我一个玩具
- 否则妈妈就奖励我一套试卷
"""
yuwen = input("请输入小明的语文分数")
shuxue = input("请输入小明的数学分数")
# 注意点: yuwen和shuxue都是字符串,但是我们的分数是数值类型,所以我们需要进行数据类型的转换
yuwen = float(yuwen)
shuxue = float(shuxue)
# print(yuwen,type(yuwen))
# print(shuxue,type(shuxue))

# 先判断分数是否合法,再正常判断
# 但是,再python里面有一个语法,是其他编程语言里面都不存在,python独有的
if 0 <= yuwen <= 100 and 0 <= shuxue <= 100:
    # 语文的分数合法
    if yuwen > 80 and shuxue > 80:
        print("妈妈要奖励我一个玩具")
    else:
        print("妈妈奖励我一套试卷")
else:
    print("分数录入异常")



print('程序结束')








