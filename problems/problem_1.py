age = int(input("Enter your age : "))
def ageCheck(age):
    if age <= 3:
        print("You are child")
    elif age <= 18:
        print("You are teenage")
    else:
        print("You are adult")
        
ageCheck(age)