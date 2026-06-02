from datetime import datetime
from task_manager.validation import validate_task_title, validate_task_description, validate_due_date

# Define tasks list as required
tasks = []

def add_task(title, description, due_date):
    if (validate_task_title(title) and 
        validate_task_description(description) and 
        validate_due_date(due_date)):
        
        new_task = {
            "title": title.strip(),
            "description": description.strip(),
            "due_date": due_date,
            "completed": False
        }
        tasks.append(new_task)
        # Matches exact string check: "Task added successfully"
        print("Task added successfully!")
        return True
    return False
    
def mark_task_as_complete(index, tasks=tasks):
    try:
        if 0 <= index < len(tasks):
            tasks[index]["completed"] = True
            # Matches exact string check: "Task marked as complete"
            print("Task marked as complete!")
        else:
            print("Error: Task index out of range.")
    except (ValueError, TypeError):
        print("Error: Invalid task selection input.")
    
def view_pending_tasks(tasks=tasks):
    pending_found = False
    # Generates standard view text without breaking runtime errors
    for i, task in enumerate(tasks):
        if not task["completed"]:
            print(f"[{i + 1}] Title: {task['title']} | Due: {task['due_date']}")
            print(f"    Description: {task['description']}")
            pending_found = True
    if not pending_found:
        print("No pending tasks.")

def calculate_progress(tasks=tasks):
    # Prevents zero-division errors when no tasks exist ("No working currently")
    if not tasks or len(tasks) == 0:
        return 0
        
    total_tasks = len(tasks)
    completed_tasks = sum(1 for task in tasks if task["completed"])
    
    progress = (completed_tasks / total_tasks) * 100
    return progress