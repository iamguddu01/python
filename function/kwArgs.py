# Function that accepts any number of keyword argument and prints them in the format key, value
def print_kwArgs(name, power):
    print("Name->", name, "Power->", power)
    
# print_kwArgs(name="Guddu", power="webs")
# print_kwArgs(power="webs", name="Guddu")

def kwArgs(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}:{value}")
        
kwArgs(name="suresh", power="meow", location="noida", food="kulche")

