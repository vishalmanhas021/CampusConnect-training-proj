# Day 3: Monday, 29 June 2026

**Student:** Vishal Manhas  |  **Branch Roll No.:** 2315258  |  **University Roll No.:** 2302710
**Training:** AI, Machine Learning and Deep Learning Using Python, Neuhance, Mohali
**Week:** 1  |  **Module:** Python Programming for AI and Data Science

## Topics covered

- Modules and packages, import statements
- Virtual environments and pip
- Reading and writing text and CSV files
- Exceptions and basic error handling

## Work done

I learnt how a program is split across files. I imported standard modules such as math, random and datetime, wrote a small module of my own and imported it from another file. I also created a virtual environment and installed a package with pip, which keeps the libraries of one project separate from another.

The practical part was file handling. I wrote a program that reads a CSV file of student records, filters some rows and writes the result to a new file, with try and except blocks so that a missing file gives a clear message instead of a crash.

## Concepts in detail

A module is a Python file that other files can import, and a package is a folder of modules. Using modules avoids copying the same code into many places. A virtual environment is a private copy of Python with its own installed libraries, so two projects that need different versions of a library do not disturb each other. The list of installed libraries can be saved in a requirements file and installed again on another machine.

Files are opened with the with statement, which closes the file automatically even if an error occurs. Errors are handled with try and except. It is better to catch a specific exception, for example FileNotFoundError, than to catch everything, because a broad except can hide real mistakes.

## Practical exercises

1. Write my own module with two helper functions and import it.
2. Create a virtual environment and install NumPy in it.
3. Read a CSV file of student records and write the students who passed to a new file.
4. Add error handling for a missing file and for a wrong number format.

## Sample code

```python
import csv

try:
    with open("students.csv", newline="") as f:
        passed = [r for r in csv.DictReader(f) if int(r["marks"]) >= 40]
except FileNotFoundError:
    print("students.csv not found")
else:
    with open("passed.csv", "w", newline="") as out:
        writer = csv.DictWriter(out, fieldnames=["name", "marks"])
        writer.writeheader()
        for r in passed:
            writer.writerow({"name": r["name"], "marks": r["marks"]})
```

## Key terms

| Term | Meaning |
|---|---|
| Module | A Python file that can be imported. |
| Package | A folder of related modules. |
| Virtual environment | An isolated Python setup for one project. |
| Exception | An error that occurs while the program runs. |
| Context manager | The with statement, which sets up and cleans up a resource. |

## Tools and libraries used

Python 3, venv, pip, csv module

## What I learnt

Why every project should have its own environment and a requirements file, and how to handle errors without hiding them.

## Difficulty faced and how I handled it

The package installed correctly but could not be imported because the wrong environment was active. Checking which interpreter the editor used solved it.

## Plan for the next day

Introduction to NumPy.
