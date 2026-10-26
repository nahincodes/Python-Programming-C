# Lab 03 - Problem 5
# marks to grade (AIUB grading system)
#
# 90-100 : A+   (4.00)
# 85-89  : A    (3.75)
# 80-84  : B+   (3.50)
# 75-79  : B    (3.25)
# 70-74  : C+   (3.00)
# 65-69  : C    (2.75)
# 60-64  : D+   (2.50)
# 50-59  : D    (2.25)
# < 50   : F    (0.00)

marks = float(input("Enter marks (0-100): "))

if marks < 0 or marks > 100:
    print("Invalid marks!")
elif marks >= 90:
    print("Grade: A+")
elif marks >= 85:
    print("Grade: A")
elif marks >= 80:
    print("Grade: B+")
elif marks >= 75:
    print("Grade: B")
elif marks >= 70:
    print("Grade: C+")
elif marks >= 65:
    print("Grade: C")
elif marks >= 60:
    print("Grade: D+")
elif marks >= 50:
    print("Grade: D")
else:
    print("Grade: F")
