# Day 7: Friday, 03 July 2026

**Student:** Vishal Manhas  |  **Branch Roll No.:** 2315258  |  **University Roll No.:** 2302710
**Training:** AI, Machine Learning and Deep Learning Using Python, Neuhance, Mohali
**Week:** 2  |  **Module:** Data Exploration and Visualization

## Topics covered

- Exploratory Data Analysis (EDA)
- Descriptive statistics: mean, median, mode, variance, standard deviation
- Distributions and skewness
- Categorical against numerical summaries

## Work done

I carried out a first full exploratory analysis on a practice dataset. I looked at its size, column types and summary statistics, studied how each numerical column was distributed, and compared groups with pivot tables and groupby summaries.

I also wrote down observations in plain sentences after each step, for example which columns looked skewed and which categories were rare. This habit makes it easier to explain the findings later and to choose features for a model.

## Concepts in detail

Exploratory Data Analysis means looking at the data from many sides before building a model. For numerical columns I looked at the mean, the median, the standard deviation and the minimum and maximum. When the mean and the median differ a lot, the distribution is usually skewed. For categorical columns, value_counts showed how many rows each category has and whether some categories are very rare.

Comparing groups was the most useful step. A pivot table showed the average of one column for every combination of two categories, which made patterns visible that single summaries hide. I also learnt to write my observations in words at every step, because an analysis that cannot be explained is of little use.

## Practical exercises

1. Summarise every numerical column with describe.
2. Count the categories of each text column.
3. Check the skew of the marks column.
4. Build a pivot table of average marks by branch and gender.
5. Write five short observations about the dataset.

## Sample code

```python
print(df.describe())
print(df["category"].value_counts())
print(df["marks"].skew())
print(df.pivot_table(values="marks", index="branch", columns="gender", aggfunc="mean"))
```

## Key terms

| Term | Meaning |
|---|---|
| EDA | Exploratory data analysis. |
| Skewness | A measure of how lopsided a distribution is. |
| Variance | The average squared distance from the mean. |
| Pivot table | A table that summarises one value across two categories. |
| Distribution | How the values of a column are spread. |

## Tools and libraries used

Pandas, NumPy, Jupyter Notebook

## What I learnt

EDA is a conversation with the data. The questions asked at this stage decide which models make sense later.

## Difficulty faced and how I handled it

The summary table was hard to read with many columns, so I selected only the columns relevant to each question.

## Plan for the next day

Charts with Matplotlib and Seaborn.
