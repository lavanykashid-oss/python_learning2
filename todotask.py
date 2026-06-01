FILE_NAME = "tasks.txt"


# Add Task
def add_task():
    task = input("Enter task: ")

    with open(FILE_NAME, "a") as file:
        file.write(task + "\n")

    print("Task added successfully!")

while True:
    print("1. Add Task")

    choice = input("Enter task choice:")

    if choice == "1":
        add_task()








