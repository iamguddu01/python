# Map in python 
# list of numbers
nums = [1, 2, 3, 4]

# square each number
result = map(lambda x: x*x, nums)

print(list(result))


def square(x):
    return x*x

nums = [1,2,3,4]

result = map(square, nums)
print(list(result))



# Filter in python 
nums = [1,2,3,4,5,6]

# keep even numbers
result = filter(lambda x: x % 2 == 0, nums)

print(list(result))



# Reduce in python 
from functools import reduce

nums = [1,2,3,4]

result = reduce(lambda a,b: a+b, nums)

print(result)

# Example 2

nums = [1,2,3,4]

product = reduce(lambda a,b: a*b, nums)

print(product)



# Example using all three
from functools import reduce

nums = [1,2,3,4,5,6]

# square numbers
squares = list(map(lambda x: x*x, nums))

# even numbers
evens = list(filter(lambda x: x % 2 == 0, nums))

# sum
total = reduce(lambda a,b: a+b, nums)

print(squares)
print(evens)
print(total)