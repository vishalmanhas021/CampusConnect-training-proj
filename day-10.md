# Day 10: Wednesday, 08 July 2026

**Student:** Vishal Manhas  |  **Branch Roll No.:** 2315258  |  **University Roll No.:** 2302710
**Training:** AI, Machine Learning and Deep Learning Using Python, Neuhance, Mohali
**Week:** 2  |  **Module:** Machine Learning Fundamentals

## Topics covered

- Logistic regression for classification
- K-Nearest Neighbours (KNN)
- Confusion matrix, accuracy, precision, recall and F1-score
- Cross-validation

## Work done

Today was about classification. I trained a logistic regression model and a KNN model on the same labelled dataset and compared them. I changed the value of k in KNN and saw how a very small k followed the noise in the data while a very large k ignored useful detail.

I evaluated the models with a confusion matrix, accuracy, precision, recall and the F1-score, and then used 5-fold cross-validation to get a more stable estimate than a single split gives. This was the first time I saw that accuracy alone can be misleading when the classes are not balanced.

## Concepts in detail

Logistic regression is a classifier despite its name. It computes a weighted sum of the features and turns it into a probability between 0 and 1 with the sigmoid function. KNN has no training step in the usual sense. It stores the examples, and to classify a new point it looks at the k closest ones and takes a vote. KNN depends on distance, so features on very different scales should be scaled first.

A confusion matrix counts true and false positives and negatives. Precision is the share of predicted positives that are correct, recall is the share of real positives that were found, and the F1-score is their harmonic mean. Cross-validation repeats the train and test split several times on different parts of the data and averages the score.

## Practical exercises

1. Train logistic regression and KNN on the same data.
2. Print a classification report for each.
3. Try k = 1, 3, 5, 11 and 21 and note the test accuracy.
4. Run 5-fold cross-validation for both models.

## Sample code

```python
from sklearn.linear_model import LogisticRegression
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import classification_report
from sklearn.model_selection import cross_val_score

for model in (LogisticRegression(max_iter=1000), KNeighborsClassifier(n_neighbors=5)):
    model.fit(X_train, y_train)
    print(type(model).__name__)
    print(classification_report(y_test, model.predict(X_test)))
    print("CV accuracy:", cross_val_score(model, X, y, cv=5).mean())
```

## Key terms

| Term | Meaning |
|---|---|
| Sigmoid | A function that maps any number to a value between 0 and 1. |
| Precision | True positives divided by all predicted positives. |
| Recall | True positives divided by all real positives. |
| F1-score | The harmonic mean of precision and recall. |
| Cross-validation | Repeated train and test splits to get a stable score. |

## Tools and libraries used

scikit-learn, Pandas, Matplotlib

## What I learnt

Which metric to use depends on the problem, and cross-validation gives a more honest picture than one lucky split.

## Difficulty faced and how I handled it

Precision and recall were confusing at first. Working them out by hand from a small confusion matrix made the difference clear.

## Plan for the next day

Decision trees, random forest and SVM.
