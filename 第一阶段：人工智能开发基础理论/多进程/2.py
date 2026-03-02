import os
import time
from multiprocessing import Process

def func1():
    print("Function1 is running ")
    time.sleep(2)
    print("Function2 has finished")

def func2():
    print("Function2 is running")
    p1 = os.getpid()
    print(p1)
    time.sleep(2)
    print("Function2 has finished")

if __name__ == '__main__':
    start = time.time()

    p2 = Process(target=func2)
    p2.start()

    pid = p2.pid

    func1()

    p2.join()

    total = time.time() - start
    print(pid)
    print(total)

