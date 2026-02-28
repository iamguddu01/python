# Scope -> The region of the program where a variable is defined and can be accessed.
username = "govind"
def func():
    username = "Guddu bhaiya"
    print(username)

func() # Output: Guddu bhaiya
print(username) # Output: govind

x = 99
def func2():
    x = 88
    print(x)

func2() # Output: 88
print(x) # Output: 99   

# def func3():
#     global x
#     x = 77
#     print(x)

# func3() # Output: 77
# print(x) # Output: 77

def f1():
    x = 10
    def f2():
        print(x)
    f2()
f1() # Output: 10