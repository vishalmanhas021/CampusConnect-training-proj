# Day 17: Friday, 17 July 2026

**Student:** Vishal Manhas  |  **Branch Roll No.:** 2315258  |  **University Roll No.:** 2302710
**Training:** AI, Machine Learning and Deep Learning Using Python, Neuhance, Mohali
**Week:** 4  |  **Module:** Final Project

## Topics covered

- Choosing a problem for the capstone project
- Discussion of the project idea with the mentor
- Requirement analysis and user roles
- Planning the modules and the database

## Work done

Today the capstone project began. After discussing a few ideas, I decided to build CampusConnect, a campus portal that combines lost and found, a grievance helpdesk and an events hub. The idea was chosen because each module has a natural place for machine learning: similarity matching for lost and found items and text classification for grievances.

I listed the user roles (student, faculty, staff, organiser and administrator), wrote down the main requirements of each module and drew a first version of the database tables. I also divided the work into stages so that a working part of the system would exist at the end of every stage.

## Concepts in detail

Choosing the project was a matter of balancing interest with what could be finished. CampusConnect solves problems that I had seen on campus, and each module has a natural use of the machine learning from the syllabus. Lost and found uses text and image similarity from the NumPy, OpenCV and cosine similarity work. The helpdesk uses the TF-IDF and Logistic Regression classifier from the classification days. The events hub is mostly application logic and gives the project a third, independent module.

I wrote the requirements for each role. A student reports items, files grievances and registers for events. Staff handle the queue of their own department. An organiser publishes events and manages rosters. An administrator approves events, manages users and sees analytics. From these I listed the data the system must keep (users, departments, items, matches, complaints, assignments, responses, events, registrations, notifications and audit logs) and decided that the project would use Flask, SQLite and Bootstrap.

## Practical exercises

1. Write the problem statement in three sentences.
2. List the user roles and what each may do.
3. Draw the first ER sketch with users, items, complaints and events.
4. Decide the order of the stages: login and roles, lost and found, helpdesk, events, admin and tests.
5. Note what is out of scope for now.

## Notes and outline

```text
CampusConnect/
    app/
        blueprints/   auth, main, lostfound, helpdesk, events, admin
        ai/           text_sim, image_sim, complaint_model, metrics_util
        services/     matching
        templates/    Jinja2 pages
    data/             complaints_demo.csv
    tests/            test_app.py
    config.py   init_db.py   run.py
```

## Key terms

| Term | Meaning |
|---|---|
| Scope | What the project will and will not include. |
| Role | A set of permissions given to a type of user. |
| Requirement | A statement of what the system must do. |
| ER diagram | A drawing of tables and their relationships. |
| Increment | A part of the system that is built and tested before the next part. |

## Tools and libraries used

Pen and paper, draw.io style sketches, Visual Studio Code

## What I learnt

A project is easier to finish when the problem is clear, the scope is limited and the data model is thought through before coding.

## Difficulty faced and how I handled it

There were more ideas than time. I kept to three modules and left out the rest for the future scope.

## Plan for the next day

Build the data and the machine learning components.
