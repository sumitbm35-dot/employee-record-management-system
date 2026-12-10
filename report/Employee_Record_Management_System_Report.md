# Employee Record Management System (ERMS)

**Mini Project Report — Topic 6 (Python CLI & Git/GitHub Laboratory)**  
**GitHub Repository:** https://github.com/sumitbm35-dot/employee-record-management-system  
**Release Tag:** `v1.0`  
**Date:** December 10, 2026

---

## Group Members & Roles

| Member | Primary Responsibilities | Git Author Identity |
| :--- | :--- | :--- |
| **Sumit B M** | Project architecture, `Employee` data model, GitHub repository setup, PR review/merge, release tagging | `Sumit B M <sumitbm35@users.noreply.github.com>` |
| **Ananya Rao** | `.gitignore` setup, JSON atomic persistence (`storage.py`), core `EmployeeService` logic, revert verification | `Ananya Rao <ananya.rao@team-erms.local>` |
| **Rohan Kulkarni** | Interactive & scripted CLI (`cli.py`, `main.py`), `feature-banner` rebase fix, `count_employees` cherry-pick | `Rohan Kulkarni <rohan.kulkarni@team-erms.local>` |
| **Priya Nair** | Automated unit test suite (`tests/test_employee_rms.py`), clone & pull sync, upstream banner integration | `Priya Nair <priya.nair@team-erms.local>` |

---

## 1. Problem Statement & Objectives

The **Employee Record Management System (ERMS)** is a command-line application developed in Python 3.12 to manage organizational employee records cleanly and reliably. Per Topic 6 requirements, the system provides:

1. **Add Employee Details**: Register employees with unique Employee ID, Full Name, Department, Designation, Salary, and Email with strict field validation.
2. **Display Records**: Render all records (or department-filtered subsets) in formatted ASCII tables sorted by ID, name, department, or salary.
3. **Search by Employee ID**: Perform case-insensitive lookup of any employee record, showing metadata and full salary revision history.
4. **Update Salary**: Revise an employee's salary with validation, audit trail logging (`SalaryHistoryEntry`), and persistent storage updates.
5. **Version Control & Collaboration**: Demonstrate all 13 Git and GitHub operations in a single shared repository with multi-author commits, branches, pull requests, conflict resolution, tagging, inspection, analysis, and safe reverting.

---

## 2. System Architecture & Module Design

```text
employee-record-management-system/
├── .gitignore
├── README.md
├── main.py
├── employee_rms/
│   ├── __init__.py
│   ├── models.py      # Employee & SalaryHistoryEntry dataclasses + regex/numeric validation
│   ├── storage.py     # Atomic JSON persistence (data/employees.json) + audit logger (logs/app.log)
│   ├── service.py     # CRUD, search_by_id, update_salary, department payroll aggregation
│   └── cli.py         # Interactive menu [0-7], ASCII table formatters, --demo mode
└── tests/
    ├── __init__.py
    └── test_employee_rms.py  # 6 automated unit tests covering all core workflows
```

### Key Design Highlights

- **Atomic Persistence (`employee_rms/storage.py`)**: Records are written to `employees.tmp` and atomically swapped to `employees.json`, preventing partial writes.
- **Audit Logging**: Operational events (`ADD_EMPLOYEE`, `UPDATE_SALARY`, `DELETE_EMPLOYEE`) are logged to `logs/app.log`, which is excluded from version control via `.gitignore`.
- **Salary Revision History (`employee_rms/models.py`)**: Every salary update appends a `SalaryHistoryEntry` storing `previous_salary`, `new_salary`, `changed_at`, and `reason`.

---

## 3. Application Execution & Automated Verification

### 3.1 Scripted End-to-End Demonstration (`--demo`)

Running `python main.py --demo` seeds 5 sample employees, adds `EMP106` (Divya Menon), displays the sorted employee table, searches for `EMP103` (Vikram Desai), updates his salary from `88,000.00` to `96,500.00` with audit history, and prints the department payroll summary.

![ERMS Demo Part 1](./screenshots/01a_app_demo_part1.png)

![ERMS Demo Part 2](./screenshots/01b_app_demo_part2.png)

### 3.2 Interactive CLI Session

The interactive menu (`python main.py`) allows users to load sample data `[7]`, add new employees `[1]`, display formatted tables `[2]`, search by Employee ID `[3]`, revise salaries `[4]`, inspect department payroll summaries `[5]`, delete records `[6]`, and exit cleanly `[0]`.

![ERMS Interactive Part 1](./screenshots/02a_app_interactive_part1.png)

![ERMS Interactive Part 2](./screenshots/02b_app_interactive_part2.png)

### 3.3 Automated Unit Test Suite

Six `unittest` cases in `tests/test_employee_rms.py` verify ID normalization, duplicate-ID rejection, department filtering, salary history persistence across reloads, negative salary rejection, and employee deletion.

![Unit Test Results](./screenshots/03_app_tests.png)

---

## 4. Demonstration of Git & GitHub Operations (1–13)

### Operation 1: Repository Initialization
Created a local repository on branch `main`, configured Git identity, staged `README.md`, `employee_rms/__init__.py`, and `employee_rms/models.py`, and recorded the root commit (`be7f527`).

![Git Op 1](./screenshots/04_git_op01_init.png)

### Operation 2: `.gitignore` Configuration
Added `.gitignore` to exclude `logs/`, `*.log`, `*.tmp`, `__pycache__/`, and `.env`. Verified with `git status` and `git status --ignored -s` (`!! logs/`, `!! session_cache.tmp`).

![Git Op 2](./screenshots/05_git_op02_gitignore.png)

### Operation 3: Branching and Merging
Created `feature-branch`, implemented `storage.py` and `service.py` (authored by Ananya Rao, `cd098bd`), and merged into `main` using `--no-ff` (`e4b8e09`).

![Git Op 3](./screenshots/06_git_op03_branch_merge.png)

### Operation 4: Stashing
Modified `README.md`, saved the uncommitted work with `git stash push -m "wip: add CLI demo usage to README"`, switched cleanly to `feature-cli` to build the CLI, then returned to `main` and restored the changes via `git stash pop`.

![Git Op 4](./screenshots/07_git_op04_stash.png)

### Operation 5: Fetch, Rebase, and Conflict Resolution
Created `feature-banner` (`0a2d305`) updating the CLI banner while an upstream commit (`d2f2e20`) updated the same line on `origin/main`. Ran `git fetch origin` and `git rebase origin/main`, resolved the resulting `CONFLICT (content)` in `employee_rms/cli.py`, staged the fix, completed `git rebase --continue`, and merged into `main`.

![Git Op 5](./screenshots/08_git_op05_fetch_rebase.png)

### Operation 6: GitHub Collaboration (Push, Pull Request, Review & Merge)
Pushed `feature-cli` to GitHub, opened Pull Request #1 via `gh pr create`, reviewed and commented using `gh pr view` and `gh pr comment`, merged via `gh pr merge --merge`, and pulled `main` locally.

![Git Op 6](./screenshots/09_git_op06_github_pr.png)

### Operation 7: Cloning and Pulling
Cloned the GitHub repository into `employee-record-management-system-clone`, authored and ran `tests/test_employee_rms.py` (Priya Nair, `81510f1`), pushed to GitHub, and synchronized the primary local repository via `git pull origin main`.

![Git Op 7](./screenshots/10_git_op07_clone_pull.png)

### Operation 8: Tagging (`v1.0`)
Created an annotated tag named `v1.0`, verified tag metadata with `git show v1.0 --stat`, and pushed the tag to GitHub (`git push origin v1.0`).

![Git Op 8](./screenshots/11_git_op08_tagging.png)

### Operation 9: Commit History (5 Most Recent Commits)
Displayed the five most recent commits using `git log -n 5 --oneline --decorate` and `git log -n 5 --stat`.

![Git Op 9](./screenshots/12_git_op09_history.png)

### Operation 10: Cherry-Pick
Created `hotfix-validation` with two commits (`count_employees` helper and experimental scratch notes), switched to `main`, and selectively transferred only the `count_employees` commit (`8078a6f`) using `git cherry-pick`.

![Git Op 10](./screenshots/13_git_op10_cherry_pick.png)

### Operation 11: Commit Inspection (`git show`)
Inspected individual commit diffs, metadata, and file changes with `git show e8c6bae` and `git show 73ea45d`.

![Git Op 11](./screenshots/14_git_op11_git_show.png)

### Operation 12: Git Analysis (`log`, `--author`, `shortlog`, `blame`)
Analyzed repository history with `git log --oneline --graph --decorate`, filtered commits by author (`--author="Ananya Rao"`), summarized contributor counts (`git shortlog -sn --all`), and inspected line-by-line authorship (`git blame -L 1,35 employee_rms/service.py`).

![Git Op 12](./screenshots/15_git_op12_git_analysis.png)

### Operation 13: Reverting Without Deleting History
Introduced an erroneous threshold commit (`b13c2fd`) that caused unit tests to fail, then safely reversed it with `git revert HEAD --no-edit` (`73ea45d`), preserving full audit history and restoring all 6 passing tests.

![Git Op 13](./screenshots/16_git_op13_revert.png)

---

## 5. Conclusion

The Employee Record Management System cleanly fulfills all functional requirements of Topic 6 and demonstrates a complete, collaborative Git & GitHub engineering workflow across 4 contributors, multiple feature/hotfix branches, Pull Request #1, annotated release `v1.0`, rebase conflict resolution, cherry-picking, commit analysis, and non-destructive reverting.
