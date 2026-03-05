# Normal function
def add(a, b):
    return a + b

print(add(3, 4))


# Lambda function
add = lambda a, b: a + b
print(add(3, 4))


# Lambda function to square a number
square = lambda x: x * x

print(square(5))  # Output: 25


# Lambda function with two arguments
add = lambda a, b: a + b

print(add(10, 20))  # Output: 30


nums = [1, 2, 3, 4]

# Multiply each number by 2
result = list(map(lambda x: x * 2, nums))

print(result)


nums = [1, 2, 3, 4, 5, 6]

# Get even numbers
evens = list(filter(lambda x: x % 2 == 0, nums))

print(evens)



students = [
    ("Govind", 85),
    ("Aman", 70),
    ("Ravi", 90)
]

# Sort by marks
students.sort(key=lambda x: x[1])

print(students)