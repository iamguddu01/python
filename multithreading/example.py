'''Multithreading in Python means running multiple threads (smaller units of a process)
at the same time to perform tasks concurrently. It is mainly used for I/O-bound operations
like file reading, network calls, or database queries.'''


import threading
import time

def task(name):
    print(f"{name} started")
    time.sleep(2)
    print(f"{name} finished")

t1 = threading.Thread(target=task, args=("Thread-1",))
t2 = threading.Thread(target=task, args=("Thread-2",))

t1.start()
t2.start()

t1.join()
t2.join()

print("Program finished")