# Tuples -> Immutable sequences
# Creating a tuple
my_tuple = (1, 2, 3, 4, 5)
print(my_tuple) # This will print the tuple (1, 2, 3, 4, 5)
print(my_tuple[0]) # This will print the first element of the tuple which is 1
print(my_tuple[1:4]) # This will print the elements from index 1 to index 3 which are (2, 3, 4)
print(len(my_tuple)) # This will print the length of the tuple which is 5
print(my_tuple + (6, 7)) # This will concatenate the tuple with another tuple (6, 7) and print (1, 2, 3, 4, 5, 6, 7)
print(my_tuple * 2) # This will repeat the tuple twice and print (1, 2, 3, 4, 5, 1, 2, 3, 4, 5)
print(3 in my_tuple) # This will check if the number 3 is present in the tuple and print True
print(10 in my_tuple) # This will check if the number 10 is present in the tuple and print False

# tuples are immutable, which means that you cannot change the elements of a tuple after it has been created. However, you can create a new tuple by concatenating or slicing existing tuples.
new_tuple = my_tuple + (6, 7) # This will create a new tuple by concatenating my_tuple with another tuple (6, 7)
print(new_tuple) # This will print the new tuple (1, 2, 3, 4, 5, 6, 7)
sliced_tuple = my_tuple[1:4] # This will create a new tuple by slicing my_tuple from index 1 to index 3
print(sliced_tuple) # This will print the sliced tuple (2, 3, 4)
print(my_tuple.count(2)) # This will count the number of occurrences of the number 2 in the tuple and print 1
print(my_tuple.index(4)) # This will return the index of the first occurrence of the number 4 in the tuple and print 3

# Unwapping a tuple is a way to assign the values of a tuple to individual variables. This can be done using the unpacking operator *.
a, b, c, d, e = my_tuple # This will unpack the values of my_tuple into individual variables a, b, c, d, and e
print(a) # This will print the value of a which is 1
print(b) # This will print the value of b which is 2
print(c) # This will print the value of c which is 3
print(d) # This will print the value of d which is 4

# Nested tuples are tuples that contain other tuples as elements. They can be used to represent complex data structures.
nested_tuple = ((1, 2), (3, 4), (5, 6)) # This will create a nested tuple where each element is a tuple
print(nested_tuple) # This will print the nested tuple ((1, 2), (3, 4), (5, 6))
print(nested_tuple[0]) # This will print the first element of the nested tuple which is (1, 2)
print(nested_tuple[1][0]) # This will print the first element of the second tuple in the nested tuple which is 