import random
print(random.random())

print(random.randint(1, 50))

names = ["Govind", "Rahul", "Aman"]
print(random.choice(names))

nums = [1, 2, 3, 4, 5]
random.shuffle(nums)
print(nums)

# Random Sample (No Repetition)
random.sample(nums, 3)