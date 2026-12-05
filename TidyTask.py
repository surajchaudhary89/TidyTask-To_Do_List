tasks = []

def show_tasks():
    if len(tasks) == 0:
        print("No tasks found! \n")
    else:
        for i, task in enumerate(tasks):
            print(f'{i+1}). {task}')
        print("list ends here... \n")
def add_task(task):
    if task in tasks:
        print("Task already exists!")
    elif task is None:
        print("Please enter valid input!")
    else:
        tasks.append(task)
        print(f'{task} added successfully! Choose Show Tasks to view updated list! \n')

def delete_task(task):
    if task is None:
        print("Invalid Inpur!!!")
    elif task not in tasks:
        print("Task not found!")
        print(f'{task} deleted successfully! Choose Show Tasks to view updated list! \n')

def save_task_list(list, filename):
    with open(filename, 'w', encoding='utf-8') as file:
        for i in list:
            file.write(f'{i}\n')

while True:
    print("Choose one of the below given options: \n")
    print("1). Show Tasks")
    print("2). Add Task")
    print("3). Delete Task")
    print("4). Exit And Save \n")

    choice = int(input("Enter the Serial No. of Your Choice: "))

    if choice == 1:
        show_tasks()
    elif choice == 2:
        task = input("Enter the task to be added!")
        if task is None:
            print("Invalid Input!!!")
        else:
            add_task(task)
    elif choice == 3:
        task = input("Enter the task to be deleted!")
        if task is None:
            print("Invalid Input!!!")
        elif task in tasks:
            tasks.remove(task)
        else:
            print("No such task found!")
    elif choice == 4:
        save_task_list(tasks, 'task_list.txt')
        print("\nAn updated list has been saved!")
        print("Thanks for visintg us!\n")
        break
    else:
        print("Please enter the correct serial no.!!!")
    
    