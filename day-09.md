# Day 9: Tuesday, 07 July 2026

**Student:** Vishal Manhas  |  **Branch Roll No.:** 2315258  |  **University Roll No.:** 2302710
**Training:** AI, Machine Learning and Deep Learning Using Python, Neuhance, Mohali
**Week:** 2  |  **Module:** Machine Learning Fundamentals

## Topics covered

- Artificial intelligence, machine learning and deep learning
- Supervised and unsupervised learning
- Features, labels and the train and test split
- Linear regression

## Work done

The module on machine learning began with the difference between supervised learning, where examples come with answers, and unsupervised learning, where the model looks for structure on its own. I installed scikit-learn and learnt its common pattern: create a model, fit it on training data and predict on new data.

As a first model I trained a linear regression on a small dataset and drew the fitted line over the points. I split the data into a training and a test set, and compared the predictions with the true values using the mean squared error and R squared.

## Concepts in detail

In supervised learning every training example has a feature vector X and a known answer y. A regression model predicts a number, and a classification model predicts a class. The data is split into a training set, which the model learns from, and a test set, which is kept aside to measure how the model behaves on new data. A fixed random_state makes the split repeatable.

Linear regression fits a straight line, or a plane when there are several features, by choosing the coefficients that make the squared errors smallest. The mean squared error is the average of those squared errors, and R squared tells how much of the variation in y the model explains. Scikit-learn gives all models the same fit and predict interface, so changing the model later takes very little code.

## Practical exercises

1. Fit a linear regression to predict marks from study hours.
2. Draw the data points and the fitted line.
3. Calculate the mean squared error and R squared on the test set.
4. Compare the scores on training and test data.

## Sample code

```python
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model = LinearRegression().fit(X_train, y_train)
pred = model.predict(X_test)
print(mean_squared_error(y_test, pred), r2_score(y_test, pred))
```

## Key terms

| Term | Meaning |
|---|---|
| Feature | An input column used by a model. |
| Label | The correct answer the model must learn. |
| Overfitting | Learning the training data too closely and failing on new data. |
| MSE | Mean squared error, the average squared prediction error. |
| R squared | The share of variation in the target that the model explains. |

## Tools and libraries used

scikit-learn, Pandas, Matplotlib

## What I learnt

A model is judged on data it has not seen, so a separate test set is essential.

## Difficulty faced and how I handled it

My first score looked very good because I tested on the training data. Splitting the data first corrected the mistake.

## Plan for the next day

Logistic regression, KNN and metrics.
