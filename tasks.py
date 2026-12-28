from rich.console import Console
from rich.markup import escape

from storage import load_csv, save_csv

console = Console()

TASKS = "tasks.csv"
SUBTASKS = "subtasks.csv"
TASK_FIELDS = ["id", "title", "done"]
SUBTASK_FIELDS = ["id", "task_id", "title", "done"]


def next_id(rows):
    return str(max((int(row["id"]) for row in rows), default=0) + 1)


# Create
def create_task(title):
    tasks = load_csv(TASKS)
    tasks.append({"id": next_id(tasks), "title": title, "done": "no"})
    save_csv(TASKS, tasks, TASK_FIELDS)


def create_subtask(task_id, title):
    if not any(task["id"] == task_id for task in load_csv(TASKS)):
        return False
    subtasks = load_csv(SUBTASKS)
    subtasks.append({"id": next_id(subtasks), "task_id": task_id, "title": title, "done": "no"})
    save_csv(SUBTASKS, subtasks, SUBTASK_FIELDS)
    update_item(TASKS, TASK_FIELDS, task_id, "done", "no")
    return True


# Read
def list_tasks():
    tasks = load_csv(TASKS)
    subtasks = load_csv(SUBTASKS)
    if not tasks:
        console.print("No tasks yet.")
    for task in tasks:
        console.print(f"{task['id']}. {escape(task['title'])} (done: {task['done']})")
        for sub in subtasks:
            if sub["task_id"] == task["id"]:
                console.print(f"    {sub['id']}. {escape(sub['title'])} (done: {sub['done']})")


# Update (works for tasks and subtasks)
def update_item(filename, fields, item_id, key, value):
    rows = load_csv(filename)
    for row in rows:
        if row["id"] == item_id:
            row[key] = value
            save_csv(filename, rows, fields)
            return True
    return False


def has_unfinished_subtasks(task_id):
    return any(sub["task_id"] == task_id and sub["done"] == "no" for sub in load_csv(SUBTASKS))


# Delete
def delete_task(task_id):
    tasks = load_csv(TASKS)
    remaining = [task for task in tasks if task["id"] != task_id]
    if len(remaining) == len(tasks):
        return False
    save_csv(TASKS, remaining, TASK_FIELDS)
    subtasks = [sub for sub in load_csv(SUBTASKS) if sub["task_id"] != task_id]
    save_csv(SUBTASKS, subtasks, SUBTASK_FIELDS)
    return True


def delete_subtask(sub_id):
    subtasks = load_csv(SUBTASKS)
    remaining = [sub for sub in subtasks if sub["id"] != sub_id]
    if len(remaining) == len(subtasks):
        return False
    save_csv(SUBTASKS, remaining, SUBTASK_FIELDS)
    return True


def ask(prompt):
    answer = ""
    while not answer:
        answer = input(prompt).strip()
    return answer


def run():
    while True:
        console.print("\n[sky_blue2]Tasks[/sky_blue2]")
        list_tasks()
        console.print(
            "\n1. Add task       2. Add subtask\n"
            "3. Rename task    4. Rename subtask\n"
            "5. Finish task    6. Finish subtask\n"
            "7. Delete task    8. Delete subtask\n"
            "0. Exit"
        )
        choice = input("Choose a number: ").strip()
        found = True

        if choice == "0":
            break
        elif choice == "1":
            create_task(ask("Title: "))
        elif choice == "2":
            found = create_subtask(ask("Task number: "), ask("Title: "))
        elif choice == "3":
            found = update_item(TASKS, TASK_FIELDS, ask("Task number: "), "title", ask("New title: "))
        elif choice == "4":
            found = update_item(SUBTASKS, SUBTASK_FIELDS, ask("Subtask number: "), "title", ask("New title: "))
        elif choice == "5":
            task_id = ask("Task number: ")
            if has_unfinished_subtasks(task_id):
                console.print("[red]Finish its subtasks first.[/red]")
            else:
                found = update_item(TASKS, TASK_FIELDS, task_id, "done", "yes")
        elif choice == "6":
            found = update_item(SUBTASKS, SUBTASK_FIELDS, ask("Subtask number: "), "done", "yes")
        elif choice == "7":
            found = delete_task(ask("Task number: "))
        elif choice == "8":
            found = delete_subtask(ask("Subtask number: "))
        else:
            console.print("Please choose a number from the menu.")

        if not found:
            console.print("[red]That number doesn't exist.[/red]")


if __name__ == "__main__":
    run()

