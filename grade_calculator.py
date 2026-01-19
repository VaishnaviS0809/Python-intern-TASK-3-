
# Grade Calculator using Conditional Statements & Logical Flow

def calculate_grade(marks):
    if marks < 0 or marks > 100:
        return "Invalid marks! Please enter marks between 0 and 100."

    if marks >= 90:
        return "Grade A+ : Excellent"
    elif marks >= 75 and marks < 90:
        return "Grade A : Very Good"
    elif marks >= 60 and marks < 75:
        return "Grade B : Good"
    elif marks >= 50 and marks < 60:
        return "Grade C : Average"
    elif marks >= 35 and marks < 50:
        return "Grade D : Pass"
    else:
        return "Grade F : Fail"


# Main Program
try:
    marks = int(input("Enter marks (0-100): "))
    result = calculate_grade(marks)
    print(result)
except ValueError:
    print("Invalid input! Please enter numeric marks.")
