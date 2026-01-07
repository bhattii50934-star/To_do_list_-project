def add_task(task):
    with open("todo.txt", "a") as f:
        f.write(task + "\n")

def show_tasks():
    with open("todo.txt", "r") as f:
        for task in f:
            print("-", task.strip())
