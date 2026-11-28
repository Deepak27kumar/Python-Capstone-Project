
# ==========================================
# SMART TO-DO LIST MANAGER
# Task Management Module
# ==========================================

# Store all tasks

import json
import os

# JSON file for permanent storage
FILE_NAME = "tasks.json"


# Load tasks from file
def load_tasks():

    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                return json.load(file)

        except (json.JSONDecodeError, OSError):
            return []

    return []


# Save tasks to file
def save_tasks():

    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)


# Store previously saved tasks
tasks = load_tasks()



# Generate unique task ID
def generate_task_id():

    if not tasks:
        return 1

    return max(task["id"] for task in tasks) + 1


# Add new task
def add_task():

    print("\n========== ADD NEW TASK ==========")

    title = input("Enter task title: ").strip()

    if not title:
        print("Task title cannot be empty!")
        return

    description = input("Enter task description: ").strip()

    print("\nSelect Priority:")
    print("1. High")
    print("2. Medium")
    print("3. Low")

    choice = input("Enter your choice: ")

    priorities = {
        "1": "High",
        "2": "Medium",
        "3": "Low"
    }

    if choice not in priorities:
        print("Invalid priority!")
        return

    task = {
        "id": generate_task_id(),
        "title": title,
        "description": description,
        "priority": priorities[choice],
        "status": "Pending"
    }

    tasks.append(task)
    save_tasks()

    print("\nTask added successfully!")
    print("Task ID:", task["id"])


# View all tasks
def view_tasks():

    print("\n========== ALL TASKS ==========")

    if not tasks:
        print("No tasks available!")
        return

    for task in tasks:

        print("\n------------------------------")
        print("Task ID     :", task["id"])
        print("Title       :", task["title"])
        print("Description :", task["description"])
        print("Priority    :", task["priority"])
        print("Status      :", task["status"])
        print("------------------------------")

    print("\nTotal Tasks:", len(tasks))


# Update existing task
def update_task():

    print("\n========== UPDATE TASK ==========")

    if not tasks:
        print("No tasks available to update!")
        return

    view_tasks()

    try:
        task_id = int(input("\nEnter Task ID to update: "))
    except ValueError:
        print("Please enter a valid numeric ID!")
        return

    for task in tasks:

        if task["id"] == task_id:

            print("\nTask Found!")
            print("Current Title:", task["title"])

            new_title = input(
                "Enter new title (press Enter to keep old): "
            ).strip()

            if new_title:
                task["title"] = new_title

            new_description = input(
                "Enter new description (press Enter to keep old): "
            ).strip()

            if new_description:
                task["description"] = new_description

            print("\nSelect New Priority:")
            print("1. High")
            print("2. Medium")
            print("3. Low")

            choice = input("Enter choice (press Enter to skip): ").strip()

            priorities = {
                "1": "High",
                "2": "Medium",
                "3": "Low"
            }

            if choice in priorities:
                task["priority"] = priorities[choice]
            elif choice:
                print("Invalid priority! Keeping old priority.")
            save_tasks()
            print("\nTask updated successfully!")
            return

    print("Task ID not found!")


# Delete existing task
def delete_task():

    print("\n========== DELETE TASK ==========")

    if not tasks:
        print("No tasks available to delete!")
        return

    view_tasks()

    try:
        task_id = int(input("\nEnter Task ID to delete: "))
    except ValueError:
        print("Please enter a valid numeric ID!")
        return

    for task in tasks:

        if task["id"] == task_id:

            print("\nTask Found:", task["title"])

            confirm = input(
                "Are you sure you want to delete this task? (yes/no): "
            ).lower().strip()

            if confirm == "yes":

                tasks.remove(task)
                save_tasks()

                print("\nTask deleted successfully!")

            else:
                print("\nTask deletion cancelled!")

            return

    print("\nTask ID not found!")


# Mark task as completed
def complete_task():

    print("\n========== COMPLETE TASK ==========")

    if not tasks:
        print("No tasks available!")
        return

    view_tasks()

    try:
        task_id = int(input("\nEnter Task ID to complete: "))
    except ValueError:
        print("Please enter a valid numeric ID!")
        return

    for task in tasks:

        if task["id"] == task_id:

            if task["status"] == "Completed":
                print("\nThis task is already completed!")
                return

            task["status"] = "Completed"
            save_tasks()

            print("\nCongratulations!")
            print("Task marked as completed successfully!")

            return

    print("\nTask ID not found!")



# View pending tasks
def view_pending_tasks():

    print("\n========== PENDING TASKS ==========")

    pending_tasks = []

    for task in tasks:
        if task["status"] == "Pending":
            pending_tasks.append(task)

    if not pending_tasks:
        print("No pending tasks available!")
        return

    for task in pending_tasks:

        print("\n------------------------------")
        print("Task ID  :", task["id"])
        print("Title    :", task["title"])
        print("Priority :", task["priority"])
        print("Status   :", task["status"])
        print("------------------------------")

    print("\nTotal Pending Tasks:", len(pending_tasks))


# View completed tasks
def view_completed_tasks():

    print("\n========== COMPLETED TASKS ==========")

    completed_tasks = []

    for task in tasks:
        if task["status"] == "Completed":
            completed_tasks.append(task)

    if not completed_tasks:
        print("No completed tasks available!")
        return

    for task in completed_tasks:

        print("\n------------------------------")
        print("Task ID  :", task["id"])
        print("Title    :", task["title"])
        print("Priority :", task["priority"])
        print("Status   :", task["status"])
        print("------------------------------")

    print("\nTotal Completed Tasks:", len(completed_tasks))


# Display task statistics
def task_statistics():

    print("\n========== TASK STATISTICS ==========")

    total_tasks = len(tasks)

    pending_count = 0
    completed_count = 0

    for task in tasks:

        if task["status"] == "Pending":
            pending_count += 1

        elif task["status"] == "Completed":
            completed_count += 1

    if total_tasks > 0:
        completion_percentage = (
            completed_count / total_tasks
        ) * 100
    else:
        completion_percentage = 0

    print("\nTotal Tasks      :", total_tasks)
    print("Pending Tasks    :", pending_count)
    print("Completed Tasks  :", completed_count)

    print(
        "Completion Rate  :",
        round(completion_percentage, 2),
        "%"
    )

    print("\n=====================================")


# Search task by title
def search_task():

    print("\n========== SEARCH TASK ==========")

    if not tasks:
        print("No tasks available to search!")
        return

    keyword = input("Enter task title to search: ").strip().lower()

    if not keyword:
        print("Search keyword cannot be empty!")
        return

    found_tasks = []

    for task in tasks:
        if keyword in task["title"].lower():
            found_tasks.append(task)

    if not found_tasks:
        print("\nNo matching tasks found!")
        return

    print("\n========== SEARCH RESULTS ==========")

    for task in found_tasks:
        print("\n------------------------------")
        print("Task ID     :", task["id"])
        print("Title       :", task["title"])
        print("Description :", task["description"])
        print("Priority    :", task["priority"])
        print("Status      :", task["status"])
        print("------------------------------")

    print("\nTotal Matching Tasks:", len(found_tasks))
