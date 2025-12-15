tasks = []

def add_task():
    task_name = input("Enter task:")
    tasks.append({"task": task_name, "done" : False})
    print("Task added")
    
def show_tasks():
    if not tasks:
        print("No tasks available")
        return
    for i, task in enumerate(tasks):
        status = "Done" if task["done"] else "Pending"
        print(i,".", task["task"], "-", status)
        
def mark_done():
    show_tasks()
    index = int(input("Enter task number to mark done: "))
    if 0 <= index < len(tasks):
        tasks[index]["done"] = True
        print(" Task marked as done")
    else:
        print(" Invalid task number")

def delete_task():
    show_tasks()
    index = int(input("Enter task number to delete: "))
    if 0 <= index < len(tasks):
        tasks.pop(index)
        print(" Task deleted")
    else:
        print(" Invalid task number")
        
while True:
    print("\n---- TO_DO MENU------")
    print("1. Add task")
    print("2. View tasks")
    print("3. Mark task as Done")
    print("4. Delete task")
    print("5. Exit")
    
    choice = input("Enter your choice:")
    if choice == "1":
        add_task()
    elif choice =="2":
        show_tasks()
    elif choice == "3":
        mark_done()
    elif choice =="4":
        delete_task()
    elif choice == "5":
        print("GoodBye!")
        break
    else:
        print("Invalid choice")

        