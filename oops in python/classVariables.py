# Class Variables in Python -> Class variables are variables that are shared among all instances of a class. They are defined within the class but outside any instance methods. Class variables are accessed using the class name or an instance of the class. They are useful for storing data that should be consistent across all instances.
class Dog:
    species = "Canine"  # Class variable

    def __init__(self, name):
        self.name = name  # Instance variable

    def get_info(self):
        return f"{self.name} is a {Dog.species}."

# Example usage
# dog1 = Dog("Buddy")
# dog2 = Dog("Max")
# print(dog1.get_info())
# print(dog2.get_info())

class Car:
    total_cars = -1  # Class variable

    def __init__(self, brand):
        self.brand = brand # Instance variable
        Car.total_cars += 1  # Increment the class variable when a new car is created

    def get_info(self):
        return f"{self.brand} has {Car.total_cars} cars."
    
# Example usage
car1 = Car("Toyota")
car3 = Car("Toyota")
car2 = Car("Honda")
print(car1.get_info())
print(car2.get_info())
print(car3.get_info())