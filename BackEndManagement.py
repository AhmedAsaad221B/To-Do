import os
from pydoc import classname

from prettytable import PrettyTable
import pickle

dict_tasks = {}
dict_current = {}
dict_done = {}

tasks = []
currnet = []
done = []

for task in dict_tasks.values() :
    tasks.append(task)

for task in dict_current.values() :
    currnet.append(task)

for task in dict_done.values() :
    done.append(task)

# def refreshLists():
#     tasks = list(dict_tasks.values())
#     current = list(dict_current.values())
#     done = list(dict_done.values())

def showTable ():
    t = PrettyTable()
    t.add_column("Tasks" ,tasks)
    t.add_column("Current", currnet)
    t.add_column("Done", done)
    print(t)

def saveInFiles():
    with open('Tasks','wb') as file :
        pickle.dump(dict_tasks,file)
    with open('Current-Tasks','wb') as file :
        pickle.dump(dict_current,file)
    with open('Done-Tasks','wb') as file :
        pickle.dump(dict_done,file)

def loadFromFile():
    global dict_tasks, dict_current, dict_done
    if os.path.exists("Tasks"):
        with open("Tasks", "rb") as file:
            dict_tasks = pickle.load(file)

    if os.path.exists("Current-Tasks"):
        with open("Current-Tasks", "rb") as file:
            dict_current = pickle.load(file)

    if os.path.exists("Done-Tasks"):
        with open("Done-Tasks", "rb") as file:
            dict_done = pickle.load(file)

def newTask(classname ):
    dict_tasks[classname().getUrgency()] = classname().getContent()

def deleteTask (col , row):
    match col :
        case 1 :
            key = list(dict_tasks.keys())[row]
            del dict_tasks[key]
        case 2:
            key = list(dict_current.keys())[row]
            del dict_current[key]
        case 3 :
            key = list(dict_done.keys())[row]
            del dict_done[key]

def moveTask (col1 ,row1 ,col2):
    match col1:
        case 1:
            key = list(dict_tasks.keys())[row1]
            tmp = task(key ,dict_tasks[key] )
            del dict_tasks[key]
            newTask(tmp)
        case 2:
            key = list(dict_current.keys())[row1]
            tmp = task(key ,dict_current[key] )
            del dict_current[key]
            newTask(tmp)
        case 3:
            key = list(dict_done.keys())[row1]
            tmp = task(key ,dict_done[key])
            del dict_done[key]
            newTask(tmp)