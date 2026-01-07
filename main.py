import todo

while True:
    print("1. Add task")
    print("2. Show Task")
    print("3. Exit")

    choose = input("Enter choice: ")

    if choose == "1":
        task = input("Enter task: ")
        todo.add_task(task)

    elif choose == "2":
        todo.show_tasks()
    
    elif choose == "3":
        print("Exiting ... ")

    else:
        break

