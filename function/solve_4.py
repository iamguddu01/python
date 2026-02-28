# Returning multiple answers
import math
def solve(radius):
    area = radius ** 2 * math.pi
    circum = 2 * math.pi * radius
    return area, circum

print(solve(4))

a, c = solve(6)
print("Area :", round(a,3) , "Circumference :", round(c,3))
