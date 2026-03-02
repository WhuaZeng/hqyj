from multiprocessing import Queue,Process
import time

def producer(queue):
    for i in range(5):
        queue.put(f"product {i}")
        print(f"product {i}")
        time.sleep(1)

def consumer(queue):
    while True:
        product = queue.get()
        if queue.empty():
            break
        print(f"consumer:{product}")

if __name__ == '__main__':
    queue = Queue(5)
    p1 = Process(target=producer,args=(queue,))
    p1.start()

    c1 = Process(target=consumer,args=(queue,))
    c1.start()

    p1.join()
    queue.put(None)
    c1.join()
