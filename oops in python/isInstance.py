# isInstance is a built-in function in Python that checks if an object is an instance of a specified class or a subclass thereof. It takes two arguments: the object to check and the class (or a tuple of classes) to compare against. The function returns True if the object is an instance of the specified class or any of its subclasses, and False otherwise.
# Example usage
class Person:
    def __init__(self, name):
        self.name = name
        self.age = 0

class Student(Person):
    def __init__(self, name, student_id):
        super().__init__(name)  # Call the constructor of the parent class
        self.student_id = student_id

# Example usage
person1 = Person("Alice")
print(isinstance(person1, Person))  # Output: True
print(isinstance(person1, object))  # Output: True (since all classes in Python inherit from the base 'object' class)
print(isinstance(person1, str))     # Output: False (person1 is not an instance of the str class)

student1 = Student("Bob", "S123")
print(isinstance(student1, Student))  # Output: True
print(isinstance(student1, Person))   # Output: True (since Student is a subclass of Person)