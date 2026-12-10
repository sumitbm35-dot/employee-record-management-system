# Employee Record Management System

A command-line application built in Python for managing employee records, supporting adding employee details, displaying formatted records, searching by Employee ID, updating salaries with audit history, and viewing department-level payroll summaries.

## Features

- **Add Employee Details**: Register new employees with Employee ID, Full Name, Department, Designation, Salary, and Email with input validation.
- **Display Records**: Render employee records in a clean, tabular CLI view with sorting options (`emp_id`, `name`, `salary`, `department`).
- **Search by Employee ID**: Fast, case-insensitive lookup of individual employee records and salary update history.
- **Update Salary**: Adjust an employee's salary while preserving previous salary history and audit timestamps.
- **Department Payroll Summary**: Aggregate headcount, total payroll, and average salary per department.
- **Persistent JSON Storage & Logging**: Stores records in `data/employees.json` and writes operational audit logs to `logs/app.log`.

## Team Members

- **Sumit B M** — Repository Architecture, Data Model & GitHub Integration
- **Ananya Rao** — JSON Persistence, `.gitignore` & Core Service Layer
- **Rohan Kulkarni** — Interactive CLI Interface & Input Validation Hotfixes
- **Priya Nair** — Automated Unit Testing, Documentation & Rebase Verification

## Quick Start

```bash
python main.py
```

Or run a scripted non-interactive demonstration with sample records:

```bash
python main.py --demo
```

Run unit tests:

```bash
python -m unittest discover -s tests -v
```
