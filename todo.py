def To_Do_List():
        tasks_to_do = []
        print("welcome to your daily to-do list")
        print("please enter your tasks for the day.Type 'done' when you're finished")
        while True:
            task = input("enter a task:")
            if task.lower() == 'done':
                break
            tasks_to_do.append(task)
            if not tasks_to_do:
                print("you have not added any tasks for today,goodbye!")
                return
            print("\n Time to review your tasks for the day ")
            completed_tasks = []
            uncompleted_tasks = []
        for task in tasks_to_do:
            while True:
                status = input(f"Have you completed the task '{task}'? (yes/no): ")
                if status.lower() == 'yes':
                    completed_tasks.append(task)
                elif status.lower() == 'no':
                    uncompleted_tasks.append(task)
                    break
                else:
                    print("Invalid input. Please enter 'yes' or 'no'.")
        print("\nHere is your summary for the day:")
        print("Completed tasks:")
        for task in completed_tasks:
            print(f"- {task}")
        print("\nUncompleted tasks:")
        for task in uncompleted_tasks:
            print(f"- {task}")
if __name__ == "__main__":
    To_Do_List()
