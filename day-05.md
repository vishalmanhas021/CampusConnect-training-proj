# Day 5: Wednesday, 01 July 2026

**Student:** Vishal Manhas  |  **Branch Roll No.:** 2315258  |  **University Roll No.:** 2302710
**Training:** AI, Machine Learning and Deep Learning Using Python, Neuhance, Mohali
**Week:** 1  |  **Module:** Python Programming for AI and Data Science

## Topics covered

- Pandas Series and DataFrame
- Importing CSV and Excel files; exporting results
- Selecting rows and columns (loc, iloc)
- Filtering, sorting and adding columns
- groupby and aggregation

## Work done

I worked with Pandas, which handles tables of data. I loaded a CSV file into a DataFrame, looked at its first rows, column types and summary with head, info and describe, and selected data with loc, iloc and conditions.

I then added new columns, sorted the table and used groupby to find averages and counts per category. The results were saved back to CSV and Excel files. This closed the first module, and the day ended with a short set of practice questions to check the week's work.

## Concepts in detail

A Pandas Series is a labelled column and a DataFrame is a table of Series that share an index. Methods such as head, info and describe show the first rows, the column types and the main statistics, and I now run them on every new file before doing anything else. The loc selector picks data by label and iloc by position, and a condition inside the brackets filters rows.

The groupby method splits a table into groups, applies a function such as count or mean to each, and puts the result together. It answered questions like the average marks per branch in a single line. Results can be written back with to_csv or to_excel, and passing index=False keeps the extra index column out of the file.

## Practical exercises

1. Load a CSV file and list the columns with their types.
2. Select students from one branch with marks above 60.
3. Add a grade column with pd.cut.
4. Find the average marks and the number of students per grade.
5. Export the result to CSV and Excel.

## Sample code

```python
import pandas as pd

df = pd.read_csv("students.csv")
print(df.head())
df.info()
df["grade"] = pd.cut(df["marks"], [0, 40, 60, 80, 100], labels=["D", "C", "B", "A"])
print(df.groupby("grade")["marks"].agg(["count", "mean"]))
df.to_csv("students_graded.csv", index=False)
```

## Key terms

| Term | Meaning |
|---|---|
| DataFrame | A two-dimensional table of data in Pandas. |
| Index | The labels of the rows. |
| loc / iloc | Selection by label / by position. |
| groupby | Splitting data into groups and summarising each group. |
| pd.cut | Putting numbers into labelled ranges. |

## Tools and libraries used

Pandas, NumPy, Jupyter Notebook

## What I learnt

A DataFrame is the usual starting point for any analysis, and groupby answers many questions without writing a loop.

## Difficulty faced and how I handled it

Chained selections raised warnings about copies of data. Using loc for assignment removed them.

## Plan for the next day

Data cleaning and missing values.
