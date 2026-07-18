import FileManagement

## want to add date for each task

class task :
    counter = 0
    def __init__(self ,content , urgency):
        task.counter += 1
        self.content = content
        self.urgenct = urgency
        self.count =task.counter




    def getContent(self):
        return self.content

    def getUrgency (self):
        return self.urgenct







