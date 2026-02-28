# Print the multiplication of a num upto 10, but skip 5th iteration
num = 2
n = 10
for i in range(1, n+1):
    if i == 5 :
        continue
    else:
        print(num, "*", i, "=", num*i)