# f = open('test.py')
# print(f.readline())
# print(f.readline())
# print(f.readline())
# print(f.readline())


for line in open('test.py'):
    print(line)

filee = open('test.py')
while True:
    l = filee.readline()
    if not l :
        break
    print(l)
    
list = [1,2,3,4,5]
I = iter(list)

print(I.__next__())
print(I.__next__())
print(I.__next__())
print(I.__next__())