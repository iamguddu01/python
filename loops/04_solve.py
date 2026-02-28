# Reverse String
str = input("Enter String to convert :")
res = ""
for ch in str:
    res = ch + res
    
print(res)