'''concurrent.futures is a Python module that provides a high-level interface
for running tasks concurrently using threads or processes. It is easier than 
manually using the threading or multiprocessing modules.'''

from concurrent.futures import ThreadPoolExecutor
import time

def task(n):
    print(f"Task {n} started")
    time.sleep(2)
    print(f"Task {n} finished")
    return n*n

with ThreadPoolExecutor(max_workers=3) as executor:
    results = executor.map(task, [1,2,3,4])

print(list(results))

# Another example
def task():
    time.sleep(2)
    return "done"

with ThreadPoolExecutor() as executor:
    future = executor.submit(task)

print(future.result())