import sys
from multiprocessing import Process
import time

def say_hello(name):
    time.sleep(2)
    print(f"hello {name},Nice to meet you")

if __name__ == '__main__':
    name = ['Zhangsan','Lisi','wangwu','Zhaoliu','Tiangqi']
    processes = []
    start = time.time()
    for i in range(len(name)):
        p = Process(target = say_hello , args = (name[i],))
        p.start()
        processes.append(p)

    for process in processes:
        process.join()

    end = time.time() - start
    print(end)