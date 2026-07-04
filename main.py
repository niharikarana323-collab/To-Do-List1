# ==============================
#      TO-DO LIST APPLICATION
# ==============================

tasks = []

while True:
    print("\n" + "=" * 45)
    print("           📝 TO-DO LIST")
    print("=" * 45)
    print("1. Add New Task")
    print("2. View Tasks")
    print("3. Mark Task as Completed")
    print("4. Delete Task")
    print("5. Exit")
    print("=" * 45)

    choice = input("Enter your choice (1-5): ")

    # Add Task
    if choice == "1":
        task = input("Enter a new task: ")

        tasks.append({
            "task": task,
            "completed": False
        })

        print("✅ Task added successfully!")

    # View Tasks
    elif choice == "2":

        if len(tasks) == 0:
            print("\n📭 No tasks available.")

        else:
            print("\n📋 Your Tasks")
            print("-" * 45)

            for i, task in enumerate(tasks, start=1):

                status = "✅ Completed" if task["completed"] else "❌ Pending"

                print(f"{i}. {task['task']} - {status}")

    # Mark Completed
    elif choice == "3":

        if len(tasks) == 0:
            print("📭 No tasks available.")

        else:
            print("\nYour Tasks:")

            for i, task in enumerate(tasks, start=1):
                status = "✅" if task["completed"] else "❌"
                print(f"{i}. {task['task']} {status}")

            try:
                number = int(input("Enter task number to mark completed: "))

                if 1 <= number <= len(tasks):
                    tasks[number - 1]["completed"] = True
                    print("🎉 Task marked as completed!")
                else:
                    print("❌ Invalid task number.")

            except ValueError:
                print("❌ Please enter a valid number.")

    # Delete Task
    elif choice == "4":

        if len(tasks) == 0:
            print("📭 No tasks available.")

        else:
            print("\nYour Tasks:")

            for i, task in enumerate(tasks, start=1):
                print(f"{i}. {task['task']}")

            try:
                number = int(input("Enter task number to delete: "))

                if 1 <= number <= len(tasks):
                    deleted = tasks.pop(number - 1)
                    print(f"🗑️ '{deleted['task']}' deleted successfully!")
                else:
                    print("❌ Invalid task number.")

            except ValueError:
                print("❌ Please enter a valid number.")

    # Exit
    elif choice == "5":
        print("\n👋 Thank you for using the To-Do List App!")
        break

    else:
        print("❌ Invalid choice! Please select a number from 1 to 5.")