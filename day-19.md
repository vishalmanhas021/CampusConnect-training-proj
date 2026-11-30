# Day 19: Tuesday, 21 July 2026

**Student:** Vishal Manhas  |  **Branch Roll No.:** 2315258  |  **University Roll No.:** 2302710
**Training:** AI, Machine Learning and Deep Learning Using Python, Neuhance, Mohali
**Week:** 4  |  **Module:** Final Project

## Topics covered

- Model evaluation: hold-out split and cross-validation
- Integrating models into the Flask application
- Role-based access, uploads and audit log
- Automated testing with pytest

## Work done

I evaluated the classifiers with a hold-out split and 5-fold cross-validation and saved the metrics to a file. The scores were close to perfect, which confirmed that the pipeline worked but also showed the limit of synthetic data, so I noted this in the project documentation.

I then connected the models to the application: new complaints get a suggested category and priority, and new lost or found reports get suggested matches. I added role-based access, CSRF protection, upload checks and the audit log, and wrote pytest tests for the main flows. Bugs found by the tests were fixed during the day.

## Concepts in detail

Evaluation used a hold-out test set and 5-fold cross-validation. The scores were close to perfect, which is unusual for a real problem and a sign that the data is too regular. I therefore decided to report them as a check that the pipeline works, and to say clearly that they do not describe real-world accuracy.

Integration meant calling the models from the right place in the application. A new complaint gets a suggested category, priority and department, and a new item report is compared with the open items of the opposite kind. Security work followed: role checks on every route, CSRF tokens on every form, upload checks and the audit log. Last, I wrote pytest tests that use Flask's test client, so that each rule is checked by a program after every change.

## Practical exercises

1. Print the confusion matrix and the cross-validation scores.
2. Connect the classifier to the grievance form.
3. Add the role decorator and test that a student gets 403 on admin pages.
4. Write tests for uploads, CSRF, claims and event capacity.
5. Run the whole test suite and fix the failures.

## Sample code

```python
# simplified example of a test (client and login are test fixtures)
def test_student_cannot_open_admin(client, login):
    login("student@campusconnect.demo")
    response = client.get("/admin/")
    assert response.status_code == 403
```

## Key terms

| Term | Meaning |
|---|---|
| Hold-out set | Data kept aside to test a trained model. |
| Confusion matrix | A table of correct and wrong predictions per class. |
| CSRF | An attack that makes a user's browser send an unwanted request. |
| Test client | A tool that sends requests to an app without a browser. |
| Regression | A change that breaks something that worked before. |

## Tools and libraries used

Flask, scikit-learn, pytest, SQLite

## What I learnt

Testing found mistakes that I would not have noticed by clicking through the pages, such as a missing permission check on one route.

## Difficulty faced and how I handled it

Several tests failed because one change affected another module. Running the full suite after every change made these problems easy to find.

## Plan for the next day

Final demonstration and project presentation.
