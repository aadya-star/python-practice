# Takes input of the marks and gives the appropriate Grade based on the marks scored.
print("Welcome to the Grade Calculator!")
marks_obtained = float(input("Enter the marks obtained: "))
if marks_obtained > 100 or marks_obtained < 0:
    print("Invalid marks. Please enter a value between 0 and 100.")
elif marks_obtained >= 90:
    print("Grade Obtained = A")
elif marks_obtained >= 75:
    print("Grade Obtained = B")
elif marks_obtained >= 60:
    print("Grade Obtained = C")
elif marks_obtained >= 40:
    print("Grade Obtained = D")
else:
    print("Grade Obtained = F (FAIL)")