from threading import Thread
import time

def say_hello(name):
    time.sleep(2)
    print(f"hello {name},Nice to meet you")

if __name__ == '__main__':
    start = time.time()
    thread1 = Thread(target=say_hello,args=('Alice',))
    thread1.start()
    say_hello('Luce')
    thread1.join()
    print(time.time()-start)

