tasks=[]

while True:
    print("\n\n-----YOUR TO DO LIST-----")
    print("|1.Add task:","\t3.Delete task|")
    
    print("|2.Show tasks","\t4.   Exit    |")
    


    choice=input("\nchoose:")

    if choice == "1":
        task=input("Enter a task:")
        tasks.append(task)
        print("Task added,","Total tasks=", len(tasks))

    elif choice == "2":
        if len(tasks)== 0:
            print("You don't have any task to do")

        else:
            for number, task in enumerate(tasks, start=1):
                print(number, task)

    elif choice == "3":
        num=input("Enter a number to delete:")
        if num.isdigit() and 1<= int(num) <=len(tasks):
            tasks.pop(int(num)-1)
            print("Deleted the task",int(num))
        else :
            print("Invalid task number")

    elif choice=="4":
        break

    else:
        print("Invalid choice")
                
    

