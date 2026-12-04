import json
from datetime import datetime
from pathlib import Path

DATA_FILE = Path(__file__).parent / "tasks.json"
VALID_PRIORITIES = {"High", "Medium", "Low"}


def load_tasks():
    if not DATA_FILE.exists():
        return []
    try:
        with DATA_FILE.open("r", encoding="utf-8") as f:
            data = json.load(f)
            return data if isinstance(data, list) else []
    except (json.JSONDecodeError, OSError):
        return []


def save_tasks(tasks):
    with DATA_FILE.open("w", encoding="utf-8") as f:
        json.dump(tasks, f, indent=2, ensure_ascii=False)


def add_task(tasks):
    print("\n--- Add New Study / Task Item ---")
    subject = input("Subject / Topic: ").strip()
    title = input("Task title: ").strip()
    due_date = input("Due date (YYYY-MM-DD, optional): ").strip()
    priority = input("Priority (High / Medium / Low) [Medium]: ").strip().capitalize()

    if not subject or not title:
        print("Subject and task title cannot be empty.")
        return

    if not priority:
        priority = "Medium"
    elif priority not in VALID_PRIORITIES:
        print("Invalid priority. Defaulting to Medium.")
        priority = "Medium"

    if due_date:
        try:
            datetime.strptime(due_date, "%Y-%m-%d")
        except ValueError:
            print("Date format should be YYYY-MM-DD. Saving without due date.")
            due_date = ""

    next_id = max((t.get("id", 0) for t in tasks), default=0) + 1
    new_task = {
        "id": next_id,
        "subject": subject,
        "title": title,
        "due_date": due_date,
        "priority": priority,
        "completed": False,
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M"),
    }
    tasks.append(new_task)
    save_tasks(tasks)
    print(f"Task #{next_id} added and saved to tasks.json.")


def view_tasks(tasks, filter_mode="all"):
    if not tasks:
        print("\nNo tasks found yet.")
        return

    if filter_mode == "pending":
        filtered = [t for t in tasks if not t.get("completed")]
        heading = "Pending Tasks"
    elif filter_mode == "completed":
        filtered = [t for t in tasks if t.get("completed")]
        heading = "Completed Tasks"
    else:
        filtered = tasks
        heading = "All Tasks"

    print(f"\n--- {heading} ({len(filtered)}) ---")
    if not filtered:
        print("Nothing to show here.")
        return

    for t in filtered:
        status = "[DONE]" if t.get("completed") else "[TODO]"
        due = f" | Due: {t['due_date']}" if t.get("due_date") else ""
        print(
            f"#{t['id']} {status} [{t.get('priority', 'Medium')}] "
            f"{t['subject']}: {t['title']}{due}"
        )


def mark_completed(tasks):
    view_tasks(tasks, filter_mode="pending")
    pending = [t for t in tasks if not t.get("completed")]
    if not pending:
        return

    choice = input("\nEnter Task ID to mark as completed: ").strip()
    if not choice.isdigit():
        print("Please enter a valid numeric Task ID.")
        return

    task_id = int(choice)
    for t in tasks:
        if t.get("id") == task_id:
            if t.get("completed"):
                print(f"Task #{task_id} is already marked as completed.")
            else:
                t["completed"] = True
                save_tasks(tasks)
                print(f"Task #{task_id} marked as completed!")
            return

    print(f"No task found with ID #{task_id}.")


def main():
    tasks = load_tasks()
    while True:
        print("\n=== Study & Task Planner CLI ===")
        print("1. Add New Task")
        print("2. View All Tasks")
        print("3. View Pending Tasks")
        print("4. Mark Task as Completed")
        print("5. Exit")

        choice = input("Choose an option (1-5): ").strip()
        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            view_tasks(tasks, "all")
        elif choice == "3":
            view_tasks(tasks, "pending")
        elif choice == "4":
            mark_completed(tasks)
        elif choice == "5":
            print("Goodbye! Keep up the great work.")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()