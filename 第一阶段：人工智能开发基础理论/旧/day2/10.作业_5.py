for j in range(1,10): # 外循环循环四次,有四行,表示外循环可以控制行
    for i in range(1,j+1):  # 内循环循环五次,有五列,表示内循环可以控制列
        print(f"{i} * {j} = {i*j}",end="\t")
    print()
