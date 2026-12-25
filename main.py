tasks=[]

while True:
    print("\n\n1.Add task:")
    print("2.Show tasks")
    print("3.Delete task")
    print("4.Exit")

    choice=input("choose:")

    if choice == "1":
        task=input("Enter a task:")
        tasks.append(task)
        print("You have added",len(tasks),"task")

    elif choice == "2":
        if len(tasks)== 0:
            print("You dont have any task to do")

        else:
            for number, task in enumerate(tasks, start=1):
                print(number, task)

    elif choice=="4":
        break
                
    

