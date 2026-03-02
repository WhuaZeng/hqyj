from multiprocessing import Event,Process
import time

def producer(event):
    event.set()
    while True:
        time.sleep(1)

def consumer1(event):
    event.wait()
    while True:
        print(5)

def consumer2(event):
    event.wait()
    while True:
        print(5)

def consumer3(event):
    event.wait()
    while True:
        print(5)

def consumer4(event):
    event.wait()
    while True:
        print(5)

def consumer5(event):
    event.wait()
    while True:
        print(5)

if __name__ == '__main__':
    event = Event()
    p = Process(target=producer,args=(event,))
    p.start()

    c1 = Process(target=consumer1,args=(event,))
    c1.start()

    c2 = Process(target=consumer1, args=(event,))
    c2.start()

    c3 = Process(target=consumer1, args=(event,))
    c3.start()

    c4 = Process(target=consumer1, args=(event,))
    c4.start()

    c5 = Process(target=consumer1, args=(event,))
    c5.start()

    p.join()
    c1.join()
    c2.join()
    c3.join()
    c4.join()
    c5.join()
