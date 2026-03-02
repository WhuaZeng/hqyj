from multiprocessing import Pool

def fibonacci(n):
    if n <= 1:
        return n
    else:
        return fibonacci(n-1) + fibonacci(n)

def hand_result(result):
    print(f"Fibonacci result: {result}")

if __name__ == '__main__':
    with Pool(processes=4) as pool:
        fib_indices = [35,36,37,38]

        results = []
        for index in fib_indices:
            result = pool.apply_async(fibonacci,(index,),callback=hand_result)
            results.append(result)

        pool.close()
        pool.join()
    print("All Fibonacci calculations are compiete.")
