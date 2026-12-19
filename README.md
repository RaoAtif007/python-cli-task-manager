# Python CLI Task Manager — Task Studio

![Task Studio](assets/task-manager-banner.svg)

A Python project containing two independent command-line programs and a responsive HTML preview. The visual theme uses **Desert Sun** (`#E8B85B`) and **Dark Blue** (`#101F3B`).

## Open the Web Preview

<p align="center">
  <a href="https://raoatif007.github.io/python-cli-task-manager/web/task-manager.html"
     target="_blank"
     rel="noopener noreferrer">
    <img src="https://img.shields.io/badge/OPEN-TASK_MANAGER-E8B85B?style=for-the-badge&labelColor=101F3B"
         alt="Open Task Manager">
  </a>

  &nbsp;&nbsp;

  <a href="https://raoatif007.github.io/python-cli-task-manager/web/task-summary.html"
     target="_blank"
     rel="noopener noreferrer">
    <img src="https://img.shields.io/badge/OPEN-TASK_SUMMARY-E8B85B?style=for-the-badge&labelColor=101F3B"
         alt="Open Task Summary">
  </a>
</p>

Open `index.html` for the project landing page. The two buttons above link to separate pages.

## Repository Structure

```text
python-cli-task-manager/
├── index.html
├── task_manager.py
├── task_summary_analyzer.py
├── README.md
├── assets/task-manager-banner.svg
└── web/
    ├── styles.css
    ├── task-manager.html
    └── task-summary.html
```

## Python Programs

### `task_manager.py`
Terminal menu for adding, displaying, searching, updating, deleting, filtering, and counting tasks.

### `task_summary_analyzer.py`
Independent terminal program that collects its own task data and reports totals, category counts, completion percentage, and pending/completed lists.

## HTML Preview

- `index.html`: landing page with navigation to both interfaces.
- `web/task-manager.html`: Add/Edit/Delete, status toggle, search, category filter, and live counts.
- `web/task-summary.html`: summary table, status filter, category breakdown, progress bar, and pending/completed lists.
- `web/styles.css`: responsive shared styling.
- `assets/task-manager-banner.svg`: custom SVG banner.

**Data note:** The HTML preview stores tasks in browser `localStorage`. The CLI programs keep their data in memory while running. They do not currently synchronize; connecting them requires a Python backend/API.

## Run the Python Programs

Python 3.8+ recommended; no external packages required.

```bash
python task_manager.py
python task_summary_analyzer.py
```

Run each command separately. Use `python3` if required by your system.

## Preview Locally

Open `index.html` in a browser, or run this from the repository root:

```bash
python -m http.server 8000
```

Then visit `http://localhost:8000`.

## Publish the HTML Preview with GitHub Pages

1. Push the repository to GitHub.
2. Open **Settings → Pages**.
3. Choose **Deploy from a branch**.
4. Select `main` and `/ (root)`, then save.
5. Open the published GitHub Pages URL. The landing page is `index.html`; the README links navigate to the two HTML pages.

## Python Concepts

Variables and data types, input/output, conditionals, loops, functions, parameters and return values, scope, string methods, lists, tuples, searching/filtering, validation, exception handling, and f-strings.

## Browser Testing Checklist

- [ ] Open landing page and navigate to both separate pages.
- [ ] Add a task and confirm it appears in the summary table.
- [ ] Edit a task and change its status.
- [ ] Confirm counts and progress update.
- [ ] Search and filter tasks.
- [ ] Delete a task.
- [ ] Refresh and confirm browser localStorage retains tasks.

Manually execute these browser checks before reporting them as passed. Test the Python CLI programs separately as well.

## Author Details

Replace placeholders before publishing:
- **GitHub Username:** `RaoAtif007`
- **Repository URL:** `https://github.com/YOUR_GITHUB_USERNAME/python-cli-task-manager`
- **Email:** `atifdilshad007@gmail.com` (optional; publish only if you want it public).

## Suggested Commit

```bash
git add .
git commit -m "Add responsive Task Studio web preview and summary dashboard"
git push origin main
```
