import sys

tasks = [  #]
    {
        "id": 1,
        "title": "Studying Python",
        "priority": "medium",
        "completed": False,
    },
    {
        "id": 2,
        "title": "Reading documentation",
        "priority": "high",
        "completed": True,
    },
]
    
id = len(tasks)

def menu():
    options = {
        1: "Create task",
        2: "Consult all tasks",
        3: "Consult pending tasks",
        4: "Search task by name",
        5: "Mark tasks as completed",
        6: "Delete tasks",
        7: "Filter tasks by priority",
        8: "Show statistics of pending and completed tasks",
        9: "Exit",
    }
    while True:
        try:
            options_text = "\n".join(f"{key}: {value}" for key, value in options.items())
            choice = int(input(f"Select an option:\n{options_text}\nEnter your choice: "))
            if choice < 1 or choice > 9:
                print("Invalid option. Please select a valid option.")
            match choice:
                case 1:
                    create_task()
                case 2:
                    consult_tasks()
                case 3:
                    consult_pending_tasks()
                case 4:
                    search_task_by_name()
                case 5:
                    mark_tasks_as_completed()
                case 6:
                    delete_tasks()
                case 7:
                    filter_tasks_by_priority()
                case 8:
                    show_statistics()
                case 9:
                    print("Exiting the program.")
                    sys.exit()
        except ValueError:
            print("Please enter a valid number.")
        except KeyboardInterrupt, EOFError:
            sys.exit("\nExiting the program.")

def main():
    menu()

#1
def create_task():
    global id
    while True:
        try:
            title = input("Enter the task title: ").strip()
            if not title:
                raise ValueError
        except ValueError:
            print("Task title cannot be empty. Please enter a valid title.")
            continue
        except KeyboardInterrupt, EOFError:
            return
        else:
            break

    while True:
        try:
            priority = input(
                "Enter the task priority "
                "(High, Medium, Low): "
                ).lower()
            if priority not in ["high", "medium", "low"]:
                raise ValueError
        except ValueError:
            print("Invalid priority. " \
            "Please enter a valid priority."
            )
            continue
        except KeyboardInterrupt, EOFError:
            return
        else:
            new_task = {
                "id": id + 1,
                "title": title,
                "priority": priority,
                "completed": False,
            }
            tasks.append(new_task)
            print(f"Task '{new_task['id']}: {new_task['title']}' created successfully.")
            id += 1
            break

def show_task(task):
        status = "Completed" if task["completed"] else "Pending"
        print(f""
            f"ID: {task['id']:3} | "
            f"Title: {task['title']:25} | "
            f"Priority: {task['priority']:6} | " 
            f"Status: {status}"
            )

#2
def consult_tasks():
    if not tasks:
        print("No tasks available.")
        return
    tasks_sorted = sorted(tasks, key=lambda x: x["priority"])
    for task in tasks_sorted:
        show_task(task)

#3
def consult_pending_tasks():
    pending_tasks = [task for task in tasks if not task["completed"]]
    if not pending_tasks:
        print("No pending tasks available.")
        return
    pending_tasks_sorted = sorted(pending_tasks, key=lambda x: x["priority"])
    for task in pending_tasks_sorted:
        show_task(task)

#4
def search_task_by_name():
    if not tasks:
        print("No tasks available.")
        return
    while True:
        try:
            name = input("Enter the task name to search: ").lower().strip()
            if not name:
                raise ValueError
            found_tasks = [task for task in tasks if name.lower() in task['title'].lower()]
            if not found_tasks:
                print(f"No tasks found with the name '{name}'.")
                break
        except KeyboardInterrupt, EOFError:
            return
        except ValueError:
            print("Invalid input. Please enter a valid task name.")
            continue  
        else:
            for task in found_tasks:
                show_task(task)
            break

#5
def mark_tasks_as_completed():
    if not tasks:
        print("No tasks available.")
        return
    while True:
        try:
            task_id = int(input(
                "Enter the task ID to mark as completed: "
                ))
            task = next((task for task in tasks if task["id"] == task_id), None)
            if not task:
                raise ValueError
        except ValueError:
            print(f"No task found with entered ID. Please enter a valid task ID.")
            continue
        except KeyboardInterrupt, EOFError:
            sys.exit("\nExiting the program.")
        else:
            if task["completed"]:
                print(f"Task '{task['id']}: {task['title']}' is already marked as completed.")
            else:
                task["completed"] = True
                print(f"Task '{task['id']}: {task['title']}' marked as completed.")
            break

#6
def delete_tasks():
    if not tasks:
        print("No tasks available.")
        return
    while True:
        try:
            task_id = int(input(
                "Enter the task ID to delete: "))
            task = next((task for task in tasks if task["id"] == task_id), None)
            if not task:
                raise ValueError
        except ValueError:
            print(f"No task found with entered ID. Please enter a valid task ID.")
            continue
        except KeyboardInterrupt, EOFError:
            sys.exit("\nExiting the program.")
        else:
            tasks.remove(task)
            print(f"Task '{task['id']}: {task['title']}' deleted successfully.")
            break

#7
def filter_tasks_by_priority():
    if not tasks:
        print("No tasks available.")
        return
    while True:
        try:
            priority = input(
                "Enter the task priority to filter "
                "(High, Medium, Low): "
                ).lower()
            if priority not in ["high", "medium", "low"]:
                raise ValueError
        except ValueError:
            print("Invalid priority. Please enter a valid priority.")
            continue
        except KeyboardInterrupt, EOFError:
            sys.exit("\nExiting the program.")
        else:
            filtered_tasks = [task for task in tasks if task["priority"] == priority]
            if not filtered_tasks:
                print(f"No tasks found with priority '{priority}'.")
            else:
                for task in filtered_tasks:
                    show_task(task)
            break

#8
def show_statistics():
    if not tasks:
        print("No tasks available.")
        return
    print("Statistics of pending and completed tasks:")
    print("Completed tasks:")
    completed_tasks = [task for task in tasks if task["completed"]]
    if not completed_tasks:
        print("No completed tasks available.")
    else:
        for task in completed_tasks:
            show_task(task)

    print("Pending tasks:")
    pending_tasks = [task for task in tasks if not task["completed"]]
    if not pending_tasks:
        print("No pending tasks available.")
    else:
        for task in pending_tasks:
            show_task(task)

if __name__ == "__main__":
    main()