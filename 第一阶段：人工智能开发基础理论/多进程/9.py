from multiprocessing import Process,Value,Array

def func(num,array):
    num.value += 1
    for i in range(len(array)):
        array[i] += 1

if __name__ == '__main__':
    num = Value('i',0)
    array = Array('i',range(10))

    p = Process(target=func,args=(num,array))
    p.start()
    p.join()

    print(num.value)
    print(array[:])