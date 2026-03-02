from multiprocessing import Condition,Process
import time

def producer(condition):
    while True:
        condition.acquire()
        condition.notify_all()
        condition.release()
        time.sleep(3)

def consumer(condition,number):
    while True:
        condition.acquire()
        print(f"{number}正在等待condition")
        condition.wait()
        print(f"{number}已释放condition")


if __name__ == '__main__':
    condition = Condition()

    p = Process(target=producer,args=(condition,))
    p.start()

    consumers = [
        Process(target=consumer,args=(condition,1)),
        Process(target=consumer,args=(condition, 2)),
        Process(target=consumer, args=(condition, 3)),
        Process(target=consumer, args=(condition, 4)),
        Process(target=consumer, args=(condition, 5))
    ]

    for c in consumers:
        c.start()

    p.join()
    for c in consumers:
        c.join()
