# Encapsulation in Python -> Encapsulation is one of the fundamental principles of object-oriented programming (OOP). It refers to the bundling of data (attributes) and methods (functions) that operate on the data into a single unit, called a class. Encapsulation also involves restricting direct access to some of an object's components, which is typically achieved through the use of private attributes and methods.   
class BankAccount:
    def __init__(self, initial_balance=0):
        self.__balance = initial_balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
        else:
            print("Invalid deposit amount.")

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
        else:
            print("Invalid withdrawal amount.")

    def get_balance(self):
        return self.__balance
    
# Example usage
account = BankAccount(100)
account.deposit(50)
account.withdraw(30)
print("Current Balance:", account.get_balance())
# print("Attempting to access private attribute:", account.__balance)  # This will raise an AttributeError