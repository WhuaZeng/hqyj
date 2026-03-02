"""
创建一个包含10个数字的列表，编写代码实现以下功能：
- 计算列表所有元素的和
- 找出列表中的最大值和最小值
- 将列表逆序排列
"""
numbers = [12,5,8,3,17,6,24,9,1,10]
# 1. 求和
sum = 0
for num in numbers:
    sum += num
print(sum)

# 找出列表中的最大值和最小值
max_num = max(numbers)
min_num = min(numbers)
print(f"最大值~{max_num},最小值~{min_num}")

# 将列表逆序排列
# numbers.reverse()
# print(numbers)
res = numbers[::-1]
print(res)