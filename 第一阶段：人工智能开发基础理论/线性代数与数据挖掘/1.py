import numpy as np

arr = np.array([1, 2, 3, 4, 5])

my_list = [1, 2, 3, 4, 5]
print(my_list)
print(arr)
print(type(arr))

# Numpy数组可以直接进行加1操作，它会令数组中的所有的元素都去进行加1
arr = arr + 1
print(arr)

a = [1, 2, 3, 4, 5]
b = [5, 4, 3, 2, 1]
c = a + b
print(c)

c = []
for i in range(len(a)):
    c.append(a[i] + b[i])
print(c)

a = np.array([1, 2, 3, 4, 5])
b = np.array([5, 4, 3, 2, 1])
c = a + b
print(c)