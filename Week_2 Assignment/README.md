# Student Grade Calculator

## Project Overview

The Student Grade Calculator is a Python-based application developed as part of the Week 2 Internship Assignment. This program accepts a student's name and marks, validates the input, calculates the appropriate grade, and displays an encouraging message based on the student's performance.

## Objectives

* Understand conditional statements (if-elif-else)
* Implement functions in Python
* Use loops for input validation
* Handle invalid user input using exception handling
* Create a user-friendly console application

## Features

* Accepts student name and marks
* Validates marks between 0 and 100
* Handles invalid inputs using try-except
* Calculates grades automatically
* Displays encouraging messages
* Allows multiple student grade calculations in a single run
* User-friendly output formatting

## Technologies Used

* Python 3

## Grading Logic

| Marks Range | Grade |
| ----------- | ----- |
| 90 - 100    | A     |
| 80 - 89     | B     |
| 70 - 79     | C     |
| 60 - 69     | D     |
| 0 - 59      | F     |

## Function Used

### calculate_grade(marks)

This function accepts student marks and returns:

* Grade
* Encouraging message

## Input Validation

The program validates:

* Marks must be between 0 and 100
* Only numeric values are accepted
* Invalid inputs are handled gracefully

## Error Handling

The application uses try-except blocks to prevent crashes caused by invalid inputs such as letters or special characters.

## Setup Instructions

1. Install Python 3.
2. Download the project files.
3. Open the terminal in the project folder.
4. Run the program:

python grade_calculator.py

## Project Structure

Student-Grade-Calculator/

├── grade_calculator.py

├── README.md

├── test_cases.txt

├── Fullcodeoverview.png

├── Overview.png

├── Validinput.png

└── Invalidinput.png

## Screenshots

* Overview.png
* Fullcodeoverview.png
* Validinput.png
* Invalidinput.png

## Learning Outcomes

Through this project, I learned:

* Functions in Python
* Conditional Statements
* While Loops
* Exception Handling
* Input Validation
* User Interaction
* Program Flow Control

## Conclusion

This project demonstrates the use of Python programming fundamentals to create a practical Student Grade Calculator with proper validation, error handling, and user interaction.
