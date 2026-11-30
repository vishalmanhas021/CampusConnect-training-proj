# Day 1: Thursday, 25 June 2026

**Student:** Vishal Manhas  |  **Branch Roll No.:** 2315258  |  **University Roll No.:** 2302710
**Training:** AI, Machine Learning and Deep Learning Using Python, Neuhance, Mohali
**Week:** 1  |  **Module:** Python Programming for AI and Data Science

## Topics covered

- Orientation to the training and the syllabus
- Setting up Python, pip and a code editor
- Variables, data types (int, float, string, boolean)
- Operators and expressions

## Work done

The first day began with an introduction to the six-week syllabus and to how the programme is organised: theory in the first half of the session and practice in the second. I installed Python and set up Visual Studio Code, then wrote my first programs in the editor and in the terminal.

I practised with variables and the basic data types, converted between them, and wrote small programs that used arithmetic, comparison and logical operators. One exercise took a user's marks in five subjects and printed the total, percentage and a pass or fail message.

## Concepts in detail

Python is an interpreted language, which means the code is run line by line and a mistake shows up as soon as the faulty line is reached. It is also dynamically typed: I do not declare that a variable is a number or a string, and Python decides from the value. The type() function shows what Python has decided, and this became my first debugging tool.

Operators follow a fixed order of precedence, so 2 + 3 * 4 gives 14 and not 20, and brackets change the order. Comparison operators return True or False, and the logical operators and, or and not combine those values. F-strings, written as f"Total = {total}", were a neat way to put values inside a message without joining strings by hand.

## Practical exercises

1. Marks calculator that reads five subject marks and prints total, percentage and result.
2. Temperature converter from Celsius to Fahrenheit and back.
3. Simple and compound interest calculator.
4. Swapping two variables without a third variable.

## Sample code

```python
marks = [int(input(f"Marks in subject {i}: ")) for i in range(1, 6)]
total = sum(marks)
percentage = total / 5
print(f"Total = {total}, Percentage = {percentage:.2f}%")
print("Result:", "Pass" if percentage >= 40 else "Fail")
```

## Key terms

| Term | Meaning |
|---|---|
| Variable | A name that refers to a stored value. |
| Data type | The kind of value, such as int, float, str or bool. |
| Type casting | Converting a value from one type to another, for example int("5"). |
| Operator precedence | The order in which operators in an expression are evaluated. |
| f-string | A string with expressions written inside curly brackets. |

## Tools and libraries used

Python 3, Visual Studio Code, terminal

## What I learnt

How Python stores values, why data types matter when a program reads input, and how to read an error message line by line.

## Difficulty faced and how I handled it

Input from the keyboard always arrives as text, so my first calculations failed until I converted the values with int() and float().

## Plan for the next day

Conditions, loops and functions.
