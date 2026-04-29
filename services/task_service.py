task_list  = []

# Create a new task
def create_task(task):
    task_list .append(task)
    return task

# Get all the created tasks
def get_tasks():
    return task_list 
# Udpate the existing task
def update_task(update_id, updated_task):
    for task in task_list :
        if update_id == task.id:
            task.title = updated_task.title
            task.completed = updated_task.completed
            return task
    return None

# Delete the saved task
def delete_task(task_id):
    print(task_list ) 
    
    for index, task in enumerate(task_list ):
        print(type(task)) 
        if task_id == task.id:
            del task_list [index]
            return True
    return False
