import FileManagement
from BackEndManagement import *
import BackEndManagement

while True:

    showTable()
    print ("Choose an operation :")
    print("[1]: Add a task")
    print("[2]: Move a task ")
    print("[3]: Delete a task")
    print("[4]: EXIT")

    loadFromFile()

    choice = int(input())
    match choice :
        case 1 :
            content = input ("Enter the task : ")
            urgency = input("enter the Urgency :")
            task = task(content , urgency)
            newTask(task)
        case 2 :
            col1 = input("Enter the number of the specific column : "
                "[1]: Tasks "
                "[2]: current "
                "[3]: done ")
            row1= input("Enter the number/row of specific task :")

            col2 = input("Enter the number of the target column : "
                        "[1]: Tasks "
                        "[2]: current "
                        "[3]: done ")
            moveTask(col1, row1, col2)
        case 3:
            col = input("Enter the number of the specific column : "
                        "[1]: Tasks "
                        "[2]: current "
                        "[3]: done ")
            row = input("Enter the number/row of specific task :")
            deleteTask(col , row)
        case 4 :
            saveInFiles()
            break