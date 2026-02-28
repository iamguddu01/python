# It's like spread operator in js
def sumAll(*args):  
    print(args)
    for i in args:
        print(i*2)
    return sum(args)

# print(sumAll(1,2))
# print(sumAll(1,2,4))
print(sumAll(1,2,4,5,6,7,8))