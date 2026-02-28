# Polymorphism in Python -> Polymorphism is another fundamental concept in object-oriented programming (OOP) that allows objects of different classes to be treated as objects of a common superclass. It enables a single interface to represent different underlying forms (data types). The most common use of polymorphism in Python is through method overriding and duck typing.
class Animal:
    def speak(self):
        pass

class Dog(Animal):
    def speak(self):
        return "Woof!"

class Cat(Animal):
    def speak(self):
        return "Meow!"

def animal_sound(animal):
    print(animal.speak())

# Example usage
dog = Dog()
cat = Cat()
animal_sound(dog)
animal_sound(cat)