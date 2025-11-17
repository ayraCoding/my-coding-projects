import json
import os
tasks_file = "tasks.json"
def load_tasks():
    if os.path.exists(tasks_file):
        with open(tasks_file, "r") as f:
            try:
                return json.load(f)
            except json.JSONDecodeError:
                print("Couldn't read tasks file — starting with empty list.")
    return []
print("welcome to your to-do list app!")
tasks = []
def save_tasks(tasks):
    with open(tasks_file, "w") as f:
        json.dump(tasks, f, indent=2)
tasks = load_tasks()
while True:
    print("\nTo-Do Menu:")
    print("1. Add task")
    print("2. Remove task")
    print("3. Show tasks")
    print("4. Quit")
    option = int(input("select your option:(1-4) "))
    if option == 1:
        print("you selected adding a task")
        new_task = str(input("select a name: "))
        tasks.append(new_task)
        save_tasks(tasks)

    elif option == 2:
        print("you selected to delete a task ")
        del_task = int(input("select which task to delete: "))

        tasks[del_task] == ""
    elif option == 3:
        print("pasting the task list: ")
        print(tasks)
    elif option == 4:
        print("you decided to close the program")
        break
