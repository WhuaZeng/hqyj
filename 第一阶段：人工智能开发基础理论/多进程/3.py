from multiprocessing import Process
import time

def say_hello(name):
    time.sleep(2)
    print(f"hello {name},Nice to meet you")

if __name__ == '__main__':
    start = time.time()
    p1 = Process(target=say_hello,args=("Alice",))
    p1.start()
    # pid = p1.pid
    say_hello("Luce")
    p1.join()
    totall =time.time() - start
    print(totall)

# from multiprocessing import Process
# import time
#
# def say_hello(name):
#     time.sleep(2)
#     print(f"hello {name},Nice to meet you")
#
# if __name__ == '__main__':
#     start = time.time()
#     p1 = Process(target=say_hello,kwargs={"name":"Alice"})
#     p1.start()
#     # pid = p1.pid
#     say_hello("Luce")
#     p1.join()
#     totall =time.time() - start
#     print(totall)
