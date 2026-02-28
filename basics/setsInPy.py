# Sets are also treated as numbers in python
setone = {1,2,3,4,4}
print(setone)

# InterSection in python 
res = setone & {1,2}
print(res)

# Union in Python
uni = setone | {5,6}
print(uni)

# Experimental
result = setone - {1,2,3,4}
print(result) # If you completely remove everything from set the output will be set() bcoz {} are representation of dict in python so identify set() the output will be set()
