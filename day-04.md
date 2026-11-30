# Day 4: Tuesday, 30 June 2026

**Student:** Vishal Manhas  |  **Branch Roll No.:** 2315258  |  **University Roll No.:** 2302710
**Training:** AI, Machine Learning and Deep Learning Using Python, Neuhance, Mohali
**Week:** 1  |  **Module:** Python Programming for AI and Data Science

## Topics covered

- NumPy arrays and their attributes
- Creating arrays: zeros, ones, arange, linspace, random
- Indexing, slicing and reshaping
- Vectorised operations and broadcasting
- Basic statistics with NumPy

## Work done

Today was an introduction to NumPy, the library on which most machine learning code in Python is built. I created one- and two-dimensional arrays, looked at their shape and data type, and practised indexing and slicing rows and columns.

I then compared a loop with a vectorised operation on the same large array and saw how much faster the NumPy version was. Other exercises used broadcasting, matrix multiplication, and functions such as mean, standard deviation, min and max along an axis.

## Concepts in detail

A NumPy array stores values of one type in a compact block of memory, and this is the reason it is much faster than a Python list for numerical work. Every array has a shape (for example 3 rows and 4 columns), a data type and a number of axes. Axis 0 runs down the rows and axis 1 across the columns, and functions such as sum and mean take an axis argument.

Vectorised operations apply to the whole array at once, so there is no need to write a loop. Broadcasting lets arrays of different shapes work together when the shapes are compatible, for example adding a row of values to every row of a matrix. This is the same style of calculation that sits inside machine learning libraries.

## Practical exercises

1. Create arrays with zeros, ones, arange, linspace and random.
2. Slice a 2D array to get a block of rows and columns.
3. Compare the time of a loop and a vectorised operation over one million numbers.
4. Normalise each column of a matrix with broadcasting.
5. Multiply two matrices with dot.

## Sample code

```python
import numpy as np

a = np.arange(1, 13).reshape(3, 4)
print(a.shape, a.mean(axis=0), a.sum(axis=1))
b = a * 2 + 1            # vectorised, no loop
print(b[1:, :2])         # rows 1 onwards, first two columns
```

## Key terms

| Term | Meaning |
|---|---|
| ndarray | The NumPy array object. |
| Shape | The size of an array along each axis. |
| Axis | A direction along which an operation is applied. |
| Vectorisation | Applying an operation to a whole array without a Python loop. |
| Broadcasting | Rules that let arrays of different shapes be combined. |

## Tools and libraries used

NumPy, Python 3

## What I learnt

Machine learning data is stored as arrays, so shape, axis and broadcasting have to be clear before any model is trained.

## Difficulty faced and how I handled it

Reshaping failed whenever the number of elements did not fit the new shape. I learnt to check the shape before and after every step.

## Plan for the next day

Pandas basics and importing data.
