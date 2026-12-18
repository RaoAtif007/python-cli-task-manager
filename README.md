# Python CLI Task Manager

![CLI Task Manager banner](assets/task-manager-banner.svg)

A beginner-friendly Python command-line project containing two independent programs for organizing daily tasks and analyzing task progress.

## Project Overview

This project demonstrates menu-driven task management, input validation, Python data structures, searching/filtering, and progress reporting. Both programs run independently and do not share task data.

## Description of Both Programs

### `task_manager.py` — CLI Task Manager
- Add tasks with a title, description, category, unique ID, and initial `Pending` status.
- Display all tasks and search by ID or title.
- Update status to `Pending` or `Completed`.
- Delete tasks after confirmation.
- Filter tasks by `Study`, `Work`, `Personal`, or `Health`.
- Count total, pending, and completed tasks.
- Repeat the menu until Exit; handle invalid choices and invalid/empty inputs.

Tasks are stored in a Python list in memory and are cleared when the application closes.

### `task_summary_analyzer.py` — Task Summary and Progress Analyzer
- Independently collect a user-selected number of task titles, categories, and statuses.
- Validate task count, non-empty titles, categories, and statuses.
- Report total/completed/pending tasks and counts for each category.
- Calculate completion percentage and list pending/completed tasks.
- Handle zero tasks safely.

## Python Concepts Used

| Concept | Application |
|---|---|
| Variables and data types | Store IDs, text, counts, and task dictionaries. |
| `input()` / `print()` | Collect input and display menus/reports. |
| Conditions | Validate choices and control program flow. |
| `while` loops | Repeat menus and input validation. |
| `for` loops / `range()` | Process tasks and build reports. |
| Functions and parameters | Separate features into reusable functions. |
| Return values and scope | Return validated values/next IDs; keep application data local. |
| String methods | `.strip()`, `.title()`, `.casefold()`. |
| Lists | `.append()`, `.remove()`, filtering, and `len()`. |
| Tuples | Fixed category and status options. |
| Error handling | `try/except` for invalid numeric input. |
| f-strings | Format task details and report values. |

## Repository Structure

```text
python-cli-task-manager/
├── task_manager.py
├── task_summary_analyzer.py
├── README.md
├── TEST_RESULTS.txt
└── assets/
    └── task-manager-banner.svg
```

## Requirements

- Python 3.8 or newer recommended.
- No third-party libraries required.

Check Python: `python --version`

## How to Run Both Programs

Clone and enter the repository:

```bash
git clone https://github.com/YOUR_GITHUB_USERNAME/python-cli-task-manager.git
cd python-cli-task-manager
```

Run Program 1:

```bash
python task_manager.py
```

Run Program 2 separately:

```bash
python task_summary_analyzer.py
```

On some systems, use `python3` instead of `python`.

## Sample Input and Output

### Program 1

Sample interaction:

```text
Enter your choice (1-8): 1
Task title: Complete Python assignment
Task description: Finish functions and lists practice
Categories: Study, Work, Personal, Health
Choose category: Study
Task added successfully. Your task ID is 1.
```

When viewing tasks, the program displays:

```text
Task ID: 1
Title: Complete Python assignment
Description: Finish functions and lists practice
Category: Study
Status: Pending
```

### Program 2

Sample input: two tasks — `Read Python chapter / Study / Completed` and `Submit project / Work / Pending`.

Expected report for that input (also verified in execution tests for the same 50% calculation pattern):

```text
Total tasks: 2
Completed tasks: 1
Pending tasks: 1

Tasks by category:
Study: 1
Work: 1
Personal: 0
Health: 0

Task completion: 50.0%

Pending tasks:
- Submit project (Work)

Completed tasks:
- Read Python chapter (Study)
```

## Unit Cases & Test Cases with Test Results

Both command-line programs were executed using scripted input. Each test checked for a successful process exit and the expected output.

**Execution summary: 16 passed, 0 failed, out of 16 tests.**

| Test scenario | Result | Process exit code |
|---|---:|---:|
| P1 empty-list display | PASS | 0 |
| P1 add valid task | PASS | 0 |
| P1 empty title and description validation | PASS | 0 |
| P1 invalid category validation | PASS | 0 |
| P1 search existing and missing | PASS | 0 |
| P1 update status | PASS | 0 |
| P1 delete task | PASS | 0 |
| P1 invalid menu choice | PASS | 0 |
| P1 exit | PASS | 0 |
| P2 multiple valid tasks and category counts | PASS | 0 |
| P2 zero tasks | PASS | 0 |
| P2 empty title validation | PASS | 0 |
| P2 invalid category and status validation | PASS | 0 |
| P2 100 percent completion | PASS | 0 |
| P2 zero percent completion | PASS | 0 |
| P2 mixed completion | PASS | 0 |

Coverage includes valid and invalid inputs, empty task lists, search success/failure, status updates, deletion, invalid menu choices, zero tasks, and 100%/0%/mixed completion. The test execution log is in `TEST_RESULTS.txt`. Re-run the programs on your own computer before submission.

## Author Details

Replace these placeholders before publishing:

- **GitHub Username:** `YOUR_GITHUB_USERNAME`
- **GitHub Repository URL:** `https://github.com/YOUR_GITHUB_USERNAME/python-cli-task-manager`
- **Email Address:** `YOUR_EMAIL_ADDRESS`

Only publish an email address if you are comfortable making it public.

## Future Improvements

- Save tasks permanently with JSON or SQLite.
- Add due dates and priorities.
- Add a dedicated automated test suite.

## License

Add a license if you want others to reuse or modify this project.
