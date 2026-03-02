from multiprocessing import Lock,Queue,Process,current_process
import time

def producer(queue):
    while True:
        for i in range(5):
            queue.put("hello")
        time.sleep(2)

def consumer(queue,lock):
    while True:
        lock.acquire()
        if not queue.empty():
            res = queue.get()
            print(f"{current_process().name}:{res}")
        lock.release()
# def consumer(queue,lock):
#     while True:
#         with lock:
#             if not queue.empty():
#                 res = queue.get()
#                 print(f"{current_process().name}:{res}")


if __name__ == '__main__':
    queue = Queue(10)
    lock = Lock()

    p = Process(target=producer,args=(queue,))
    p.start()

    c_1 = Process(target=consumer,args=(queue,lock))
    c_1.start()

    c_2 = Process(target=consumer,args=(queue,lock))
    c_2.start()

    c_3 = Process(target=consumer,args=(queue,lock))
    c_3.start()

    c_3 = Process(target=consumer,args=(queue,lock))
    c_3.start()

    c_4 = Process(target=consumer,args=(queue,lock))
    c_4.start()

    c_5 = Process(target=consumer,args=(queue,lock))
    c_5.start()

    p.join()

    c_1.join()
    c_2.join()
    c_3.join()
    c_4.join()
    c_5.join()

