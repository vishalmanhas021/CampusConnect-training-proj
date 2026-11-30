# Day 12: Friday, 10 July 2026

**Student:** Vishal Manhas  |  **Branch Roll No.:** 2315258  |  **University Roll No.:** 2302710
**Training:** AI, Machine Learning and Deep Learning Using Python, Neuhance, Mohali
**Week:** 3  |  **Module:** Advanced Machine Learning

## Topics covered

- Naive Bayes classifier
- Clustering: K-Means and hierarchical clustering
- Choosing the number of clusters (elbow method)
- Hyperparameter tuning with GridSearchCV

## Work done

I trained a Naive Bayes classifier, which works well on text because it treats words as independent evidence, and compared it with the earlier models. For unsupervised learning I ran K-Means on unlabelled data, used the elbow method to choose the number of clusters and also drew a dendrogram with hierarchical clustering.

The last exercise was hyperparameter tuning. I used GridSearchCV with cross-validation to search over values such as tree depth and the SVM regularisation parameter, and noted down which settings improved the score. This finished the machine learning module.

## Concepts in detail

Naive Bayes applies Bayes' theorem with the simple assumption that the features are independent of each other. The assumption is rarely true, but the classifier is fast and works well for text, where each word counts as a piece of evidence. K-Means divides unlabelled data into k groups by moving k centres until each point is near its centre.

To choose k with the elbow method, I plotted the total within-cluster distance for several values of k and looked for the point where the curve stops falling quickly. Hierarchical clustering joins the closest points step by step and the result is shown as a dendrogram. Hyperparameters, such as tree depth or the SVM parameter C, are set before training, and GridSearchCV tries combinations of them with cross-validation.

## Practical exercises

1. Train a Naive Bayes model on a small text dataset.
2. Run K-Means for k from 1 to 8 and draw the elbow curve.
3. Draw a dendrogram with SciPy.
4. Tune C and the kernel of an SVM with GridSearchCV.

## Sample code

```python
from sklearn.cluster import KMeans
from sklearn.model_selection import GridSearchCV
from sklearn.svm import SVC

inertia = [KMeans(n_clusters=k, n_init=10, random_state=42).fit(X).inertia_
           for k in range(1, 9)]
grid = GridSearchCV(SVC(), {"C": [0.1, 1, 10], "kernel": ["linear", "rbf"]}, cv=5)
grid.fit(X_train, y_train)
print(grid.best_params_, grid.best_score_)
```

## Key terms

| Term | Meaning |
|---|---|
| Naive Bayes | A classifier based on Bayes' theorem and independent features. |
| Clustering | Grouping similar items without labels. |
| Inertia | The sum of squared distances to the nearest cluster centre. |
| Hyperparameter | A setting chosen before training. |
| Grid search | Trying every combination from a list of settings. |

## Tools and libraries used

scikit-learn, SciPy, Matplotlib

## What I learnt

Tuning should always be judged with cross-validation, otherwise it only teaches the model to fit one particular split.

## Difficulty faced and how I handled it

A large grid took a long time to run. I reduced the grid and tried the coarse values first.

## Plan for the next day

Artificial neural networks.
