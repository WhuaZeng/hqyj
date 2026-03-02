x = ["青椒炒肉","米饭"]
def fun():
    # 但是你是在局部作用域追加了,我们在外部作用域当中进行输出
    x.append("帝王蟹")
    print(x)
    return x

fun()
print(x)  # 三个