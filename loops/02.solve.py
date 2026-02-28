# count of even nums
n = 10
count = 0
for i in range(1, n+1):
    if i % 2 == 0:
        count += 1
    
print(count)