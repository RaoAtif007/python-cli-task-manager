"""Collect task data and generate a task progress report."""

CATEGORIES = ("Study", "Work", "Personal", "Health")
STATUSES = ("Pending", "Completed")


def get_non_negative_integer(prompt):
    """Return an integer greater than or equal to zero."""
    while True:
        raw_value = input(prompt).strip()
        try:
            number = int(raw_value)
            if number >= 0:
                return number
            print("Please enter zero or a positive whole number.")
        except ValueError:
            print("Invalid number. Please enter a whole number.")


def get_non_empty_title():
    """Return a non-empty task title."""
    while True:
        title = input("Task title: ").strip()
        if title:
            return title
        print("Task title cannot be empty. Please try again.")


def get_category():
    """Return a valid category."""
    while True:
        print("Categories:", ", ".join(CATEGORIES))
        category = input("Task category: ").strip().title()
        if category in CATEGORIES:
            return category
        print("Invalid category. Choose Study, Work, Personal, or Health.")


def get_status():
    """Return a valid status."""
    while True:
        print("Statuses:", ", ".join(STATUSES))
        status = input("Task status: ").strip().title()
        if status in STATUSES:
            return status
        print("Invalid status. Choose Pending or Completed.")


def collect_tasks(task_count):
    """Collect task dictionaries and return them in a list."""
    tasks = []
    for task_number in range(1, task_count + 1):
        print(f"\n--- Task {task_number} of {task_count} ---")
        task = {
            "title": get_non_empty_title(),
            "category": get_category(),
            "status": get_status(),
        }
        tasks.append(task)
    return tasks


def generate_report(tasks):
    """Print totals, category counts, completion rate, and task lists."""
    total = len(tasks)
    completed_tasks = [task for task in tasks if task["status"] == "Completed"]
    pending_tasks = [task for task in tasks if task["status"] == "Pending"]
    completion_percentage = (len(completed_tasks) / total * 100) if total else 0.0

    print("\n========== TASK PROGRESS REPORT ==========")
    print(f"Total tasks: {total}")
    print(f"Completed tasks: {len(completed_tasks)}")
    print(f"Pending tasks: {len(pending_tasks)}")

    print("\nTasks by category:")
    for category in CATEGORIES:
        category_count = sum(1 for task in tasks if task["category"] == category)
        print(f"{category}: {category_count}")

    print(f"\nTask completion: {completion_percentage:.1f}%")

    print("\nPending tasks:")
    if pending_tasks:
        for task in pending_tasks:
            print(f"- {task['title']} ({task['category']})")
    else:
        print("None")

    print("\nCompleted tasks:")
    if completed_tasks:
        for task in completed_tasks:
            print(f"- {task['title']} ({task['category']})")
    else:
        print("None")


def main():
    """Run the independent task summary analyzer."""
    print("========== TASK SUMMARY & PROGRESS ANALYZER ==========")
    task_count = get_non_negative_integer("How many tasks do you want to analyze? ")

    if task_count == 0:
        print("\nNo tasks entered. An empty summary will be generated.")

    tasks = collect_tasks(task_count)
    generate_report(tasks)


if __name__ == "__main__":
    main()
