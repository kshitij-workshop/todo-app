# ToDo app 
import json
# load_data loads opens the file named 'tasks.txt' in read mode and returns its data to caller function
def load_data():
    try:
      with open('tasks.txt', 'r') as file:
          tasks = json.load(file)
          for task in tasks:
              if 'status' not in task:
                  task['status'] = 'pending'
          return tasks
    except FileNotFoundError:
        return []


# save-tasks opens the file 'tasks.txt' in write mode and overwrite the new data and save it 
def save_tasks(tasks):
    with open('tasks.txt', 'w') as file:
        json.dump(tasks, file, indent=4)


# Displays the all task lists available in 'tasks.txt' when it was called  
def list_all_tasks(tasks):
    print("\n")
    print("*" * 70)
    print("Your To Do List")
    if not tasks:
        print("No Tasks Yet, Add one to get started")
    else:
        for index, task in enumerate(tasks, start=1):
            print(f"{index}. {task['name']}, Time: {task['time']}, Status : {task['status']}")
        # print("\n")
    print("*" * 70)


# Add new tasks to the 'tasks.txt'
def add_new_task(tasks):
    task = input("Enter New Task : ")
    if task == 'q':
        return
    else:
        time = input("Enter When to Perform This Task : ")
        tasks.append({'name': task, 'time': time, 'status': "pending"})
        save_tasks(tasks)
        print(f"{task} added succesfully")



# update the status of task to completed or pending
def update_status(tasks):
    list_all_tasks(tasks)
    if not tasks:
        return
    user_index = input("Enter index of task : ")
    if user_index == 'q':
        return
    try:
        index = int(user_index)
        if 1 <= index <= len(tasks):
            current_status = tasks[index-1]['status']
            if current_status == 'pending':
                tasks[index-1]['status'] = 'completed'
                print(f"Well Done! Task {index} marked as completed")
            else:
                tasks[index-1]['status'] = 'pending'
                print(f"Task {index} marked back to pending")
            save_tasks(tasks)
        else:
            print("Invalid Task Number")
    except ValueError:
        print(" Invalid input. Please enter a number.")



# deletes a task from list of all tasks
def delete_a_task(tasks):
    list_all_tasks(tasks)
    if not tasks:
        return
    
    user_index = input("Enter number of task to delete : ")
    if user_index == 'q':
        return
    try:
        index = int(user_index)
        if 1 <= index <= len(tasks):
            del tasks[index-1]
            save_tasks(tasks)
            print(f"Task {index} Deleted")
        else:
            print("Enter a valid number")
    except ValueError:
        print("Please enter a number or q only.")
#  main is the main function it first loads the task list from load_data function and run infinitely while user dont exit the app
def main():
    tasks = load_data()

    while True:
        print("\n ToDo app | Choose Your Option")
        print("1. List All Tasks")
        print("2. Add a Task")
        print("3. Mark a Task As Complete")
        print("4. Delete a Task")
        print("5. Exit The App")
        choice = input("Enter Your Choice : ")

        match choice:
            case '1':
                list_all_tasks(tasks)
            case '2':
                add_new_task(tasks)
            case '3':
                update_status(tasks)
            case '4':
                delete_a_task(tasks)
            case '5':
                break
            case _:
                print("Enter a Valid Choice")
            
if __name__ == "__main__":
    main()
