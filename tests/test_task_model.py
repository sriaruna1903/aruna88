from model.task_model import Task

def test_create_task():
    task = Task("Complete Report", "Finish the monthly report", "emp1", "High")

    assert task.title == "Complete Report"
    assert task.description == "Finish the monthly report"
    assert task.assigned_to == "emp1"
    assert task.priority == "High"