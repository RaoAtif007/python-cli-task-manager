"""Interactive command-line task manager.

Tasks are stored in memory for the duration of the program.
"""

CATEGORIES = ("Study", "Work", "Personal", "Health")
STATUSES = ("Pending", "Completed")


def get_non_empty_input(prompt):
    """Return non-empty, trimmed user input."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Input cannot be empty. Please try again.")


def choose_category():
    """Ask for and return a valid task category."""
    while True:
        print("Categories:", ", ".join(CATEGORIES))
        category = input("Choose category: ").strip().title()
        if category in CATEGORIES:
            return category
        print("Invalid category. Choose Study, Work, Personal, or Health.")


def choose_status():
    """Ask for and return a valid task status."""
    while True:
        print("Statuses:", ", ".join(STATUSES))
        status = input("Choose status: ").strip().title()
        if status in STATUSES:
            return status
        print("Invalid status. Choose Pending or Completed.")


def find_task_by_id(tasks, task_id):
    """Find a task by its numeric ID, or return None."""
    for task in tasks:
        if task["id"] == task_id:
            return task
    return None


def display_task(task):
    """Print all fields of one task."""
    print(f"\nTask ID: {task['id']}")
    print(f"Title: {task['title']}")
    print(f"Description: {task['description']}")
    print(f"Category: {task['category']}")
    print(f"Status: {task['status']}")


def add_task(tasks, next_task_id):
    """Collect and append a new task; return the next available ID."""
    print("\n--- Add a New Task ---")
    title = get_non_empty_input("Task title: ")
    description = get_non_empty_input("Task description: ")
    category = choose_category()

    task = {
        "id": next_task_id,
        "title": title,
        "description": description,
        "category": category,
        "status": "Pending",
    }
    tasks.append(task)
    print(f"Task added successfully. Your task ID is {next_task_id}.")
    return next_task_id + 1


def display_all_tasks(tasks):
    """Display every task, or an empty-list message."""
    print("\n--- All Tasks ---")
    if not tasks:
        print("No tasks available.")
        return
    for task in tasks:
        display_task(task)


def search_task(tasks):
    """Search by task ID or a case-insensitive title."""
    print("\n--- Search for a Task ---")
    query = input("Enter task ID or title: ").strip()
    if not query:
        print("Search input cannot be empty.")
        return

    matches = []
    if query.isdigit():
        task = find_task_by_id(tasks, int(query))
        if task:
            matches.append(task)
    else:
        matches = [task for task in tasks if query.casefold() in task["title"].casefold()]

    if matches:
        for task in matches:
            display_task(task)
    else:
        print("Task not found.")


def update_task_status(tasks):
    """Update the status of a task selected by ID."""
    print("\n--- Update Task Status ---")
    raw_id = input("Enter task ID: ").strip()
    if not raw_id.isdigit() or int(raw_id) <= 0:
        print("Invalid task ID. Enter a positive number.")
        return

    task = find_task_by_id(tasks, int(raw_id))
    if task is None:
        print("Task ID not found.")
        return

    new_status = choose_status()
    task["status"] = new_status
    print(f"Task {task['id']} status updated to {new_status}.")


def delete_task(tasks):
    """Delete a task by ID after confirmation."""
    print("\n--- Delete a Task ---")
    raw_id = input("Enter task ID: ").strip()
    if not raw_id.isdigit() or int(raw_id) <= 0:
        print("Invalid task ID. Enter a positive number.")
        return

    task = find_task_by_id(tasks, int(raw_id))
    if task is None:
        print("Task ID not found.")
        return

    confirmation = input(f"Delete '{task['title']}'? (y/n): ").strip().casefold()
    if confirmation == "y":
        tasks.remove(task)
        print(f"Task {raw_id} deleted successfully.")
    else:
        print("Deletion cancelled.")


def display_tasks_by_category(tasks):
    """Display tasks belonging to a selected category."""
    print("\n--- Tasks by Category ---")
    category = choose_category()
    matching_tasks = [task for task in tasks if task["category"] == category]
    if not matching_tasks:
        print(f"No tasks found in the {category} category.")
        return
    for task in matching_tasks:
        display_task(task)


def count_tasks(tasks):
    """Print total, pending, and completed task counts."""
    total = len(tasks)
    pending = sum(1 for task in tasks if task["status"] == "Pending")
    completed = sum(1 for task in tasks if task["status"] == "Completed")
    print("\n--- Task Counts ---")
    print(f"Total tasks: {total}")
    print(f"Pending tasks: {pending}")
    print(f"Completed tasks: {completed}")


def display_menu():
    """Print the main application menu."""
    print("\n========== CLI TASK MANAGER ==========")
    print("1. Add a New Task")
    print("2. Display All Tasks")
    print("3. Search for a Task")
    print("4. Update Task Status")
    print("5. Delete a Task")
    print("6. Display Tasks by Category")
    print("7. Count Tasks")
    print("8. Exit")


def main():
    """Run the menu until the user chooses Exit."""
    tasks = []
    next_task_id = 1

    while True:
        display_menu()
        choice = input("Enter your choice (1-8): ").strip()

        if choice == "1":
            next_task_id = add_task(tasks, next_task_id)
        elif choice == "2":
            display_all_tasks(tasks)
        elif choice == "3":
            search_task(tasks)
        elif choice == "4":
            update_task_status(tasks)
        elif choice == "5":
            delete_task(tasks)
        elif choice == "6":
            display_tasks_by_category(tasks)
        elif choice == "7":
            count_tasks(tasks)
        elif choice == "8":
            print("Thank you for using CLI Task Manager. Goodbye!")
            break
        else:
            print("Invalid menu choice. Please enter a number from 1 to 8.")


if __name__ == "__main__":
    main()
