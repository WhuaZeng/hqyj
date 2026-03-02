"""
编写一个函数 `filter_even(lst)`，
    返回一个只包含偶数的新列表。
"""


def filter_even(lst):
    # ls = []
    # for l in lst:
    #     if l % 2 == 0:
    #         ls.append(l)
    # return ls
    return [l for l in lst if l % 2 == 0]

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9]
res = filter_even(numbers)
print(res)
