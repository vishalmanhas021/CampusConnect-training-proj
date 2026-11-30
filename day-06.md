# Day 6: Thursday, 02 July 2026

**Student:** Vishal Manhas  |  **Branch Roll No.:** 2315258  |  **University Roll No.:** 2302710
**Training:** AI, Machine Learning and Deep Learning Using Python, Neuhance, Mohali
**Week:** 2  |  **Module:** Data Exploration and Visualization

## Topics covered

- Why data cleaning matters
- Detecting and handling missing values
- Duplicates and wrong data types
- Outliers and how to detect them (IQR, z-score)

## Work done

The second week began with the part of data science that takes most of the time, which is cleaning. I worked with a deliberately messy table that had missing values, duplicate rows, numbers stored as text and a few extreme values.

I counted missing values per column and tried different treatments: dropping rows, filling with the mean or the median, and filling with the most frequent value. I also removed duplicates, corrected data types, and found outliers with the interquartile range and with z-scores before deciding whether to keep or remove them.

## Concepts in detail

Real data is rarely clean. Missing values appear as NaN, and the first step is to count them per column so that the scale of the problem is known. Dropping rows is simple but wastes data, while filling with the mean, the median or the most frequent value keeps all rows. The median is safer than the mean when a column has extreme values.

An outlier is a value far from the others. Two common ways to find one are the interquartile range rule, which marks values beyond 1.5 times the IQR from the quartiles, and the z-score, which counts how many standard deviations a value is from the mean. Finding an outlier is only the start. It could be an error, but it could also be a valid and important case, so the decision depends on the context.

## Practical exercises

1. Count missing values and plot them per column.
2. Fill numeric columns with the median and text columns with the mode.
3. Remove duplicate rows and fix wrongly typed columns.
4. Flag outliers with the IQR rule and with z-scores and compare the two results.

## Sample code

```python
print(df.isna().sum())
df["age"] = df["age"].fillna(df["age"].median())
df = df.drop_duplicates()

q1, q3 = df["salary"].quantile([0.25, 0.75])
iqr = q3 - q1
inside = df["salary"].between(q1 - 1.5 * iqr, q3 + 1.5 * iqr)
print((~inside).sum(), "possible outliers")
```

## Key terms

| Term | Meaning |
|---|---|
| NaN | The marker for a missing numeric value. |
| Imputation | Filling missing values with an estimate. |
| Outlier | A value that is very different from the rest. |
| IQR | Interquartile range, the distance between the 75th and 25th percentiles. |
| z-score | The distance of a value from the mean in standard deviations. |

## Tools and libraries used

Pandas, NumPy, Jupyter Notebook

## What I learnt

There is no single correct way to treat missing values or outliers. The choice depends on the data and the question being asked.

## Difficulty faced and how I handled it

I removed an outlier that was actually a valid value. After that I checked the context of a value before deleting it.

## Plan for the next day

Exploratory data analysis.
