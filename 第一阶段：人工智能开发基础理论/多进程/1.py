import os
from multiprocessing import Process

def func1():
    my_pid = os.getpid()
    ppid = os.getppid()
    print("执行func1的pid是:{}".format(my_pid))
    print("执行func1的ppid是:{}".format(ppid))

def func2():
    my_pid = os.getpid()
    ppid = os.getppid()
    print("执行func2的pid是:{}".format(my_pid))
    print("执行func2的ppid是:{}".format(ppid))

if __name__ == '__main__':
    p1 = Process(target=func1)
    p1.start()

    p2 = Process(target=func2)
    p2.start()

    current_pid = os.getpid()
    print("主进程的pid:{}".format(current_pid))

    p1.join()
    p2.join()

