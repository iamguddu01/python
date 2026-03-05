try:
    num = int(input("Enter a number: "))
    result = 10 / num
    print(result)

except ZeroDivisionError:
    print("You cannot divide by zero")

except ValueError:
    print("Invalid input")

finally:
    print("This block always executes")