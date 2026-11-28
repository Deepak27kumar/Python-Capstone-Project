
# ==========================================
# SMART TO-DO LIST MANAGER
# Main Application
# ==========================================

import task_manager


def display_menu():

    print("\n")
    print("=" * 45)
    print("       SMART TO-DO LIST MANAGER")
    print("=" * 45)

    print("1. Add New Task")
    print("2. View All Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Mark Task as Completed")
    print("6. Search Task")
    print("7. View Pending Tasks")
    print("8. View Completed Tasks")
    print("9. Task Statistics")
    print("10. Exit")

    print("=" * 45)


def main():

    print("\nWelcome to Smart To-Do List Manager!")

    while True:

        display_menu()

        choice = input("\nEnter your choice (1-10): ").strip()

        if choice == "1":
            task_manager.add_task()

        elif choice == "2":
            task_manager.view_tasks()

        elif choice == "3":
            task_manager.update_task()

        elif choice == "4":
            task_manager.delete_task()

        elif choice == "5":
            task_manager.complete_task()

        elif choice == "6":
            task_manager.search_task()

        elif choice == "7":
            task_manager.view_pending_tasks()

        elif choice == "8":
            task_manager.view_completed_tasks()

        elif choice == "9":
            task_manager.task_statistics()

        elif choice == "10":
            print("\nThank you for using Smart To-Do List Manager!")
            print("Goodbye!")
            break

        else:
            print("\nInvalid choice! Please select between 1 and 10.")


# Run application
if __name__ == "__main__":
    main()
