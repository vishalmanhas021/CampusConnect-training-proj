# Day 11: Thursday, 09 July 2026

**Student:** Vishal Manhas  |  **Branch Roll No.:** 2315258  |  **University Roll No.:** 2302710
**Training:** AI, Machine Learning and Deep Learning Using Python, Neuhance, Mohali
**Week:** 3  |  **Module:** Advanced Machine Learning

## Topics covered

- Decision trees and how a split is chosen
- Overfitting and tree depth
- Random forest and ensembles
- Support Vector Machines (SVM) and kernels

## Work done

The third week started with tree-based models. I trained a decision tree and plotted it so that every split could be read, and then saw it overfit when the depth was not limited. A random forest, which averages many trees, gave steadier results on the test set.

In the afternoon I trained an SVM with a linear kernel and with an RBF kernel and compared their decision boundaries on a two-feature dataset. I also looked at feature importance from the random forest to see which columns the model relied on most.

## Concepts in detail

A decision tree asks a series of yes or no questions about the features. At each node it picks the question that separates the classes best, measured by Gini impurity or entropy. A tree with no depth limit can memorise the training data, so limiting max_depth or the minimum samples per leaf is a simple remedy.

A random forest trains many trees on random samples of the rows and features and combines their votes, which lowers the variance. An SVM looks for the boundary with the largest margin between classes, and a kernel such as RBF lets the boundary bend. SVMs are sensitive to the scale of features, which is why scaling is part of the usual pipeline.

## Practical exercises

1. Train a tree without a depth limit and with max_depth of 3 and compare.
2. Plot the tree and read the first three splits.
3. Train a random forest and list the top five important features.
4. Compare linear and RBF kernels in an SVM.

## Sample code

```python
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC

tree = DecisionTreeClassifier(max_depth=4, random_state=42).fit(X_train, y_train)
forest = RandomForestClassifier(n_estimators=100, random_state=42).fit(X_train, y_train)
svm = SVC(kernel="rbf", C=1.0).fit(X_train, y_train)
print(tree.score(X_test, y_test), forest.score(X_test, y_test), svm.score(X_test, y_test))
```

## Key terms

| Term | Meaning |
|---|---|
| Gini impurity | A measure of how mixed the classes are in a node. |
| Ensemble | A group of models whose answers are combined. |
| Margin | The gap between the decision boundary and the nearest points. |
| Kernel | A function that lets an SVM draw curved boundaries. |
| Feature importance | How much each feature helped the model. |

## Tools and libraries used

scikit-learn, Matplotlib

## What I learnt

Simple models are easy to explain, ensembles are usually more stable, and a model that is perfect on training data may be poor on new data.

## Difficulty faced and how I handled it

SVM training became slow when the features had very different scales. Scaling the features with StandardScaler solved it.

## Plan for the next day

Naive Bayes, clustering and hyperparameter tuning.
