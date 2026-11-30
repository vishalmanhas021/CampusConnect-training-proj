# Day 8: Monday, 06 July 2026

**Student:** Vishal Manhas  |  **Branch Roll No.:** 2315258  |  **University Roll No.:** 2302710
**Training:** AI, Machine Learning and Deep Learning Using Python, Neuhance, Mohali
**Week:** 2  |  **Module:** Data Exploration and Visualization

## Topics covered

- Matplotlib basics: line, bar, scatter, histogram
- Seaborn: box plot, count plot, heat map, pair plot
- Titles, labels, legends and colours
- Correlation analysis

## Work done

Today I turned tables into charts. With Matplotlib I drew line, bar, scatter and histogram plots and labelled the axes, titles and legends. With Seaborn I produced box plots, count plots and pair plots with much less code.

Finally I calculated the correlation matrix of the numerical columns and showed it as a heat map. I learnt to read a correlation value carefully: a high value shows that two columns move together, but it does not show that one causes the other.

## Concepts in detail

Matplotlib is the base plotting library and gives full control over the figure, while Seaborn builds on it and makes common statistical charts with less code. A histogram shows how values are distributed, a box plot shows the median, the quartiles and outliers, a scatter plot shows the relation between two numerical columns and a count plot shows category frequencies.

The correlation coefficient ranges from -1 to +1. A value near +1 means that two columns rise together, near -1 means that one rises as the other falls, and near 0 means no straight-line relation. A heat map of the correlation matrix shows all pairs at once. It was stressed several times that correlation is not causation.

## Practical exercises

1. Draw a histogram with a density line for the marks column.
2. Make box plots of marks for each branch.
3. Draw a scatter plot of two numerical columns.
4. Plot the correlation heat map and name the strongest pair.

## Sample code

```python
import matplotlib.pyplot as plt
import seaborn as sns

fig, ax = plt.subplots(1, 2, figsize=(10, 4))
sns.histplot(df["marks"], kde=True, ax=ax[0])
sns.heatmap(df.corr(numeric_only=True), annot=True, cmap="coolwarm", ax=ax[1])
plt.tight_layout()
plt.show()
```

## Key terms

| Term | Meaning |
|---|---|
| Histogram | A chart that counts values in ranges. |
| Box plot | A chart of the median, quartiles and outliers. |
| Correlation | A measure of how two columns move together. |
| Heat map | A coloured grid showing the size of values. |
| Causation | One thing making another happen, which correlation does not prove. |

## Tools and libraries used

Matplotlib, Seaborn, Pandas

## What I learnt

A chart can show an outlier or a pattern in seconds that a table of numbers hides, and a good chart needs clear labels.

## Difficulty faced and how I handled it

The default figure size made some labels overlap. Changing the figure size and rotating the tick labels fixed this.

## Plan for the next day

Introduction to machine learning and linear regression.
