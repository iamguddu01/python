# Mode of transport
distance = int(input("Enter distance : "))
if distance < 3:
    transport = "Go by walk"
elif distance < 15:
    transport = "Go by cycle"
elif distance < 50:
    transport = "Go by bike"
else:
    transport = "Go by car"
print(transport )