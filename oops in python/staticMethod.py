# Static Methods in Python -> Static methods are methods that belong to a class rather than an instance of a class. They do not require an instance to be called and can be called on the class itself. Static methods are defined using the @staticmethod decorator. They are often used for utility functions that perform a task in isolation.
class MathUtils:
    @staticmethod
    def add(x, y):
        return x + y

    @staticmethod
    def subtract(x, y):
        return x - y

# Example usage
print(MathUtils.add(5, 3))
print(MathUtils.subtract(5, 3))
