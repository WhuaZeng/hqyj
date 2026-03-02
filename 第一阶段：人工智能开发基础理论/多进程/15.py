import time
from multiprocessing import Pool

def factorial(n):
    while True:
        if n <= 1:
            break
        print(n)
        n -= 1
        time.sleep(1)

def test1():
    print(123)

def test2():
    print(456)

if __name__ == '__main__':
    with Pool(processes=4) as pool:
        result = pool.apply(factorial,(5,))
        pool.apply(test1)
        pool.apply(test2)
