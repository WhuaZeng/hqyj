from multiprocessing import Queue,Process,Lock
import time

def task(queue,lock,count):
    while True:
        lock.acquire()
        money = queue.get()
        if money >= count:
            money -= count
            print(f"{money} - {count} = {money - count}")
        else:
            print(f"{money} - {count} = {money - count}")
            lock.release()
            queue.put(money)
            break
        queue.put(money)
        time.sleep(1)
        lock.release()

if __name__ == '__main__':
    count = 1000
    queue = Queue(5)
    queue.put(count)

    lock = Lock()
    t1 = Process(target=task,args=(queue,lock,50),name="张三")
    t2 = Process(target=task,args=(queue,lock,100),name="李四")

    t1.start()
    t2.start()

    t1.join()
    t2.join()
