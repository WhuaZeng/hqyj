from multiprocessing import Queue,Process,Semaphore
import time
import sys

def producer(queue):
    while True:
        queue.put('hello')
        time.sleep(0.5)

def comsumer1(queue,sem):
    while True:
        sem.acquire()
        if not queue.empty():
            res = queue.get()
            print(f'consumer1:{res}')
            sys.stdout.flush()
        sem.release()

def comsumer2(queue,sem):
    while True:
        sem.acquire()
        if not queue.empty():
            res = queue.get()
            print(f'consumer2:{res}')
            sys.stdout.flush()
        sem.release()

def comsumer3(queue,sem):
    while True:
        sem.acquire()
        if not queue.empty():
            res = queue.get()
            print(f'consumer:3{res}')
            sys.stdout.flush()
        sem.release()

if __name__ == '__main__':
    queue = Queue(10)
    sem = Semaphore(10)
    p1 = Process(target=producer,args=(queue,))
    p1.start()

    