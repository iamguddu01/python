# Count of +ve number
nums = [1,-2,3,4,5,-6,-7,-8,9]
count = 0
for n in nums:
    if n > 0:
        print(n, end=', ')
        count += 1
print("count of +ve nums are :",count)