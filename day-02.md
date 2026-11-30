# Day 2: Friday, 26 June 2026

**Student:** Vishal Manhas  |  **Branch Roll No.:** 2315258  |  **University Roll No.:** 2302710
**Training:** AI, Machine Learning and Deep Learning Using Python, Neuhance, Mohali
**Week:** 1  |  **Module:** Python Programming for AI and Data Science

## Topics covered

- Conditional statements (if, elif, else)
- for and while loops
- Lists, tuples, sets and dictionaries
- Defining and calling functions

## Work done

Today I moved from single statements to program flow. I wrote programs that make decisions with if and elif, repeat work with for and while loops, and stop early with break and continue.

In the second half I worked with lists, tuples, sets and dictionaries and then packaged repeated code into functions with parameters and return values. A small exercise counted how often each word appeared in a sentence using a dictionary, and another wrapped a prime-number check inside a function.

## Concepts in detail

A condition chooses between paths. With if, elif and else only the first true branch is run, so the order of the conditions matters. A for loop goes through the items of a sequence, while a while loop repeats until its condition becomes false, and I learnt to make sure that something inside the loop changes so that it can end.

Lists are ordered and can be changed, tuples are ordered and cannot be changed, sets keep only unique values, and dictionaries store key and value pairs. A function groups instructions under a name. Parameters can have default values, and variables created inside a function are not visible outside it. Writing small functions with a single job made my programs easier to test.

## Practical exercises

1. Check whether a number is prime, using a function.
2. Print the first n Fibonacci numbers.
3. Remove duplicates from a list using a set.
4. Count the frequency of each word in a sentence.
5. Build a simple menu-driven calculator with a loop.

## Sample code

```python
def word_count(text):
    counts = {}
    for word in text.lower().split():
        counts[word] = counts.get(word, 0) + 1
    return counts

print(word_count("the cat saw the dog"))
```

## Key terms

| Term | Meaning |
|---|---|
| Mutable | An object that can be changed after it is created, such as a list. |
| Immutable | An object that cannot be changed, such as a tuple or string. |
| Dictionary | A collection of key and value pairs. |
| Parameter | A name in a function definition that receives a value. |
| Scope | The part of a program where a variable can be used. |

## Tools and libraries used

Python 3, Visual Studio Code

## What I learnt

Which collection to use for which job, and why a function with a clear name makes a program easier to read and test.

## Difficulty faced and how I handled it

I mixed up lists and dictionaries when looking up values. Printing the type of the variable at each step helped me find where I had gone wrong.

## Plan for the next day

Modules, packages and file handling.
