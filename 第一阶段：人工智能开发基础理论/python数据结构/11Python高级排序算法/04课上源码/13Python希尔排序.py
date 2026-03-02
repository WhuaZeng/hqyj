# 希尔排序

def shell_sort(arr):
    n = len(arr)
    # 定一个初始的间隔
    gap = n // 2
    # 步长逐渐减小，直到为1
    while gap > 0:
        # 从间隔的索引开始，对每个子序列进行插入排序
        for i in range(gap, n):
            # 保存当前元素，以备插入到正确的位置
            temp = arr[i]
            j = i
            # 对当前元素前面的子序列进行插入排序
            # j >= gap 确保j不会超出子序列的范围
            # arr[j - gap] > temp 确保只有当子序列中的元素大于temp时才进行交换
            while j >= gap and arr[j - gap] > temp:
                # 将子序列中的元素后移，为temp腾出位置
                arr[j] = arr[j - gap]
                # 更新j的值，以继续与前面的元素比较
                j -= gap
            # 将temp插入到正确的位置
            arr[j] = temp
        # 缩小间隔，通常每次缩小为原来的一半
        gap //= 2

    return arr


# 测试代码
arr = [8, 9, 1, 7, 2, 3, 5, 4, 6, 0]
arr_shell_sort = shell_sort(arr)
print(f"希尔排序后的数组:{arr_shell_sort}")
