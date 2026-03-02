from threading import Thread
from queue import Queue
import time

def process1(thread_queue):
    print('准备接受数据')
    received_data = thread_queue.get()
    print('接收到数据为:',received_data)

if __name__ == '__main__':
    thread_queue = Queue(5)
    t1 = Thread(target=process1,args=(thread_queue,))
    t1.start()
    time.sleep(2)
    thread_queue.put('hello')
    t1.join()
