import threading
import time

def get_time():
    current_time = time.time()
    formatted_time = time.strftime('%Y-%m-%d %H:%M:%S',time.localtime(current_time))
    print(formatted_time)
    timer = threading.Timer(5,get_time)
    timer.start()

timer = threading.Timer(5,get_time)
timer.start()

print("Do some other things...")

timer.join()
