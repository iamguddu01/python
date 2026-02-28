# Closure -> A closure is a function object that has access to variables in its lexical scope, even when the function is called outside of that scope.
def outer_function(msg):
    message = msg  # This variable is in the outer function's scope

    def inner_function():
        print(message)  # The inner function can access the 'message' variable

    return inner_function  # Return the inner function, creating a closure 

def main(num):
    def actual(x):
        return x ** num # The inner function can access the 'num' variable from the outer function 
    return actual

closure_func = outer_function("Hello, World!")
closure_func()  # Output: Hello, World!

power_func = main(2)
print(power_func(5))  # Output: 25