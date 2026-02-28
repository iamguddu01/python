# A generator function that yields even numbers upto a specified limit
def even_generator(limit):
    for i in range(2, limit + 1, 2):
        # print(i)
        # return i (This will stop at first value and the remaining work will be undone)
        yield i # Yeild will preserve the state work and memory of function ans also return the value and will not stop until reach the target 
        
for num in even_generator(10): # A generator does not run immediately.
    print(num)                 # It returns a generator object.
                               # You must iterate over it to get values.

