# Multiple Inheritance: A class can inherit from more than one class. The syntax for multiple inheritance is as follows:
class Parent1:
    def method1(self):
        return "Method from Parent1"

class Parent2:
    def method2(self):
        return "Method from Parent2"

class Child(Parent1, Parent2):
    def method3(self):
        return "Method from Child"

# Example usage
child = Child()
print(child.method1())  # Output: Method from Parent1
print(child.method2())  # Output: Method from Parent2
print(child.method3())  # Output: Method from Child 