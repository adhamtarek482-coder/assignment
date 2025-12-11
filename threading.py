import threading
import time 

def print_1():
    print("start of thread", threading.current_thread().name)
    time.sleep(5)
    print("end of thread", threading.current_thread().name)


def print_2():
    print("start of thread", threading.current_thread().name)
    print("end of thread", threading.current_thread().name)

thread1 = threading.Thread(target=print_1, name="Thread 1")
thread2 = threading.Thread(target=print_2, name="Thread 2")

thread1.start()
thread2.start()