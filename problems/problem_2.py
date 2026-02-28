# Movie ticket pricing
age = int(input("Enter age to get price : "))
day = input("Enter day to get discount : ")
def pricing(age, day):
    price = 12 if age >= 18 else 8
    if day == "wednesday":
        price = price - 2
    print("Ticket price for you is", price)

pricing(age, day)