# Python Practical Training 3 — Variant 4

A console program for a dictionary of ten fictional students. Each ID maps to a tuple containing surname, first name, patronymic and a date of birth.

## Run

Python 3.8+; no additional dependencies.

    python3 task1.py
    python3 task2.py
    python3 -m unittest -v

Task 1 provides listing, insertion, deletion, sorting by ID and today's birthday search. Dates are validated using datetime.date; comparison for birthdays uses month and day only.

Task 2 extends the same dictionary and menu with lookup by birth month and counts by month. It reuses the Task 1 functions. The extensions are an individual implementation pending instructor approval or a real team review and contribution.

If completing as a team, have a teammate review the base program and implement or improve an extension on their own branch, commit their actual changes, open a pull request, and review/merge the changes together. Record real contributions only.
