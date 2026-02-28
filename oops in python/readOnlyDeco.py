# Property decorator is used to make a method read only. It means that the method can be accessed but cannot be modified.
class Car:
    def __init__(self, make, model):
        self._make = make
        self._model = model

    @property
    def make(self):
        return self._make

    @property
    def model(self):
        return self._model

# Example usage
my_car = Car("Toyota", "Corolla")
print(my_car.make)  # Output: Toyota
print(my_car.model)  # Output: Corolla  