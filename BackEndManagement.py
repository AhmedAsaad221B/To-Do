import os
from pydoc import classname
from taskClass import task

from prettytable import PrettyTable
import pickle

dict_tasks = {}
dict_current = {}
dict_done = {}

tasks = []
currnet = []
done = []

def refreshList():
    tasks.clear()
    currnet.clear()
    done.clear()

    tasks.extend(dict_tasks.values())
    currnet.extend(dict_current.values())
    done.extend(dict_done.values())



def showTable ():
    refreshList()

    max_len = max(len(tasks), len(currnet), len(done), 1)

    while len(tasks) < max_len:
        tasks.append("")

    while len(currnet) < max_len:
        currnet.append("")

    while len(done) < max_len:
        done.append("")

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
    dict_tasks[classname.getUrgency()] = classname.getContent()

def deleteTask (col , row):
    match col :
        case 1 :
            key = list(dict_tasks.keys())[row-1]
            del dict_tasks[key]
        case 2:
            key = list(dict_current.keys())[row-1]
            del dict_current[key]
        case 3 :
            key = list(dict_done.keys())[row-1]
            del dict_done[key]

def moveTask (col1 ,row1 ,col2):
    match col1:
        case 1:
            key = list(dict_tasks.keys())[row1-1]
            tmp = task(dict_tasks[key] , key )
            del dict_tasks[key]
            newTaskByChoice(tmp , col2)
        case 2:
            key = list(dict_current.keys())[row1-1]
            tmp = task(dict_current[key] , key )
            del dict_current[key]
            newTaskByChoice(tmp , col2)
        case 3:
            key = list(dict_done.keys())[row1-1]
            tmp = task(dict_done[key] , key)
            del dict_done[key]
            newTaskByChoice(tmp , col2)

def newTaskByChoice(tmp , col2):
    match col2:
        case 2:
            dict_current[tmp.getUrgency()] = tmp.getContent()
        case 3:
            dict_done[tmp.getUrgency()] = tmp.getContent()