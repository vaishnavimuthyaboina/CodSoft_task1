tasks = []

while True:
    print("\n===== TO-DO LIST =====")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        if not tasks:
            print("No tasks available.")
        else:
            for i, task in enumerate(tasks, start=1):
                print(f"{i}. {task}")

    elif choice == "2":
        task = input("Enter task: ")
        tasks.append(task)
        print("Task added successfully!")

    elif choice == "3":
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")

        num = int(input("Enter task number to update: "))
        if 1 <= num <= len(tasks):
            tasks[num - 1] = input("Enter new task: ")
            print("Task updated successfully!")

    elif choice == "4":
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")

        num = int(input("Enter task number to delete: "))
        if 1 <= num <= len(tasks):
            tasks.pop(num - 1)
            print("Task deleted successfully!")

    elif choice == "5":
        print("Thank you!")
        break

    else:
        print("Invalid choice.")