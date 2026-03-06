if (n := len("python")) > 3:
    print(n)
    
# Example of Walrus Operator

# calculate length and store it in variable 'n'
if (n := len("Govind")) > 3:
    print("Length is:", n)
    
    
    
# reading input until user types 'exit'

while (text := input("Enter something: ")) != "exit":
    print("You typed:", text)