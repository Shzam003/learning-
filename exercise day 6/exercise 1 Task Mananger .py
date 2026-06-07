import os

file_name = "tasks,txt"

def load_tasks():
    tasks = {}
    if os.path.exists(file_name):
        with open (file_name,"r") as file:
            for line in file:
                task_id, title, status = line.strip(). split (" | ")
                tasks[int(task_id)] = {"title": title, "status" : status}
    return tasks

def save_tasks(tasks):
    with open(file_name, "w") as file:
         for task_id, task in tasks.items():
            file.write(f"{task_id} | {task['title']} | {task['status']}\n")

def add_task(tasks):
    title = input("enter task title")
    task_id = max(tasks.keys(), default=0) + 1
    tasks[task_id] = {"title": title, "status": "incomplete"}
    print(f"task '{title}' added ")


def view_tasks(tasks):
    if not tasks:
      print("no tasks avilable")
    else:
        for task_id, task in tasks.items():
            print(f"[{task_id}] {task['title']} - {task["status"]}")

def mark_task_complete(tasks):
    task_id = int(input("enter task id to mark as complete"))
    if task_id in tasks :
        tasks[task_id]["status"] = "complete"
        print(f"task '{tasks[task_id]['title']}' marked as complete")
    else:
        print("task not found!")


def delete_task(tasks):
    task_id = int(input("enter task id to delete"))
    if task_id in tasks :
       delete_task = tasks.pop(task_id)
       print(f"task '{delete_task['title']}' deleted")
    else:
        print("task not found!")


def main():
    tasks = load_tasks()
    while True:
          print("\nTask manager menu:")
          print("1.Add Task")
          print("2.View Task")
          print("3.Mark Task as complete")
          print("4.Delete Task")
          print("5.Exit")
          choice = input ("enter your choice")

          if choice =="1":
            add_task(tasks)
          elif choice == "2":
            view_tasks(tasks)
          elif choice == "3":
            mark_task_complete(tasks)
          elif choice == "4":
            delete_task(tasks)
          elif choice == "5":
              save_tasks(tasks)
              print("goodbye")
              break
          else:
              print("invalid choice try agin")
if __name__ == "__main__":
    main()
