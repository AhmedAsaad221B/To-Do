import FileManagement
from BackEndManagement import *
import BackEndManagement
from taskClass import task

loadFromFile()
while True:

    showTable()
    print ("Choose an operation :")
    print("[1]: Add a task")
    print("[2]: Move a task ")
    print("[3]: Delete a task")
    print("[4]: EXIT")



    choice = int(input())
    match choice :
        case 1 :
            content = input ("Enter the task : ")
            urgency = input("enter the Urgency :")
            taskObj = task(content , urgency)
            newTask(taskObj)
        case 2 :
            col1 = int(input("Enter the number of the specific column : "
                "[1]: Tasks "
                "[2]: current "
                "[3]: done "))
            row1= int(input("Enter the number/row of specific task :"))

            col2 = int(input("Enter the number of the target column : "
                        "[2]: current "
                        "[3]: done "))
            moveTask(col1, row1, col2)
        case 3:
            col = int(input("Enter the number of the specific column : "
                        "[1]: Tasks "
                        "[2]: current "
                        "[3]: done "))
            row = int(input("Enter the number/row of specific task :"))
            deleteTask(col , row)
        case 4 :
            saveInFiles()
            break
           