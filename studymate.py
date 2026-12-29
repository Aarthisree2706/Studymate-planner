tasks = []
completed_tasks = []

print("===== STUDYMATE =====")
print("Your Smart Study Planner")

while True:

    print("\n1. Add Task")
    print("2. View Tasks")
    print("3. Complete Task")
    print("4. Delete Task")
    print("5. View Progress")
    print("6. Exit")

    choice = int(input("\nEnter your choice: "))

    if choice == 1:
        task = input("Enter your task: ")
        tasks.append(task)
        print("Task added successfully!")

    elif choice == 2:
        print("\nYour Tasks:")

        if len(tasks) == 0:
            print("No pending tasks")
        else:
            for i, task in enumerate(tasks, 1):
                print(i, ".", task)

    elif choice == 3:
        task = input("Enter completed task: ")

        if task in tasks:
            tasks.remove(task)
            completed_tasks.append(task)
            print("Task completed!")
        else:
            print("Task not found!")

    elif choice == 4:
        task = input("Enter task to delete: ")

        if task in tasks:
            tasks.remove(task)
            print("Task deleted!")
        else:
            print("Task not found!")

    elif choice == 5:
        print("\n===== PROGRESS =====")
        print("Pending tasks:", len(tasks))
        print("Completed tasks:", len(completed_tasks))
        print("Total tasks:", len(tasks) + len(completed_tasks))

    elif choice == 6:
        print("Thank you for using StudyMate!")
        break

    else:
        print("Invalid choice!")
