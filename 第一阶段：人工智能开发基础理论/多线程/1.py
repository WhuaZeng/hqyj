import time
from threading import Thread

def func1():
    print("Function 1 is running")
    time.sleep(2)
    print("Function 1 has finished")

def func2():
    print("Function 1 is running")
    time.sleep(2)
    print("Function 1 has finished")

if __name__ == '__main__':
    start = time.time()

    process = Thread(target=func2)
    process.start()
    
    func1()

    process.join()

    print("Total time: ", time.time() - start)
