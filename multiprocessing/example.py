'''Multiprocessing in Python means running multiple processes simultaneously,
where each process has its own memory and Python interpreter. This allows true parallel execution,
especially for CPU-heavy tasks'''

from multiprocessing import Process
import time

def task():
    print("Task started")
    time.sleep(2)
    print("Task finished")

p1 = Process(target=task)
p2 = Process(target=task)

p1.start()
p2.start()

p1.join()
p2.join()

print("Program finished")

# Example using ProcessPoolExecutot
from concurrent.futures import ProcessPoolExecutor

def square(n):
    return n * n

if __name__ == "__main__":
    with ProcessPoolExecutor() as executor:
        results = executor.map(square, [1, 2, 3, 4, 5])

    print(list(results))