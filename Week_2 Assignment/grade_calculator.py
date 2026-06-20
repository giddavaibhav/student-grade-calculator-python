"""
Student Grade Calculator
Week 2 Internship Assignment

Developed By: Gidda Vaibhav

Concepts Used:
- Functions
- If-Elif-Else
- While Loop
- Input Validation
- Exception Handling
"""

def calculate_grade(marks):
    if marks >= 90:
        return "A", "Excellent! Outstanding Performance! 🌟"
    elif marks >= 80:
        return "B", "Great Job! Keep up the good work! 👍"
    elif marks >= 70:
        return "C", "Good effort! You can do even better! 💪"
    elif marks >= 60:
        return "D", "Keep improving! 📈"
    else:
        return "F", "Don't give up! Study Hard 💡"
while True:

    name = input("\nEnter your name: ")
    while True:
        try:
            marks = int(input("Enter your marks (0-100): "))

            if 0 <= marks <= 100:
                break
            else:
                print("Please enter a valid mark between 0 and 100.")

        except ValueError:
            print("Please enter a valid intenger.")
    grade, message = calculate_grade(marks)
    print("\n RESULT")
    print("-" * 30)
    print("Student Name :", name)
    print("Marks        :", marks)
    print("Grade        :", grade)
    print("Message      :", message)
    
    choice = input("\nDo you want to calculate another student? (yes/no): ").lower()
    if choice != "yes":
        print("\nThank you for using Student Grade Calculator! 😊")
        break