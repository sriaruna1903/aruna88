from model.db_singleton import Database
from model.task_model import Task

db = Database()

# Add task
def add_task(title, desc, emp, priority):
    task = Task(title, desc, emp, priority)
    db.tasks.append(task)

# Get all tasks (Sorted by priority)
def get_all_tasks():
    return sorted(db.tasks, key=lambda x: x.priority)

# Get employee tasks
def get_employee_tasks(name):
    return [t for t in db.tasks if t.assigned_to.lower() == name.lower()]

# Update status
def update_status(title, name):
    for t in db.tasks:
        if t.title == title and t.assigned_to == name:
            t.status = "Completed"
