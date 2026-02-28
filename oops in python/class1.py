class Car:
    def __init__(self, userBrand, userModel): # Constructor
        self.brand = userBrand
        self.model = userModel
        
    def details(self):
        return f"{self.brand} => {self.model}" 
    
# my_car = Car("Toyota", "Fortuner")
# print(my_car.brand)
# print(my_car.model)
# print(my_car.details())


# Inhertance
class ElectricCar (Car) :
    def __init__(self, userBrand, userModel, batterySize):
        super().__init__(userBrand, userModel)
        self.battery = batterySize
        
my_tesla = ElectricCar("Tesla", "Model S", "85KWH")
print(my_tesla.details())