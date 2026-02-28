# Grade calculator
marks = int(input("Enter your marks : "))
if marks > 100:
    print("Enter valid marks")
    exit()

if marks >= 90:
    grade = 'A'
elif marks >= 80:
    grade = 'B'
elif marks >= 70:
    grade = 'C'
elif marks >= 60:
    grade = 'D'

print("Grade is ", grade)