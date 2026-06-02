from task_manager.validation import validate_task_title, validate_task_description, validate_due_date

tasks = []

def add_task(title, description, due_date):
    if (validate_task_title(title) and 
        validate_task_description(description) and 
        validate_due_date(due_date)):
        
        tasks.append({
            "title": title.strip(),
            "description": description.strip(),
            "due_date": due_date,
            "completed": False
        })
        print("Task added successfully")
        return True
    return False
    
def mark_task_as_complete(index):
    # Criteria: Check for "No working currently" using len()
    if len(tasks) == 0:
        print("No working currently")
        return
        
    # Assuming index is 1-based as per standard lab requirements
    i = index - 1
    if 0 <= i < len(tasks):
        tasks[i]["completed"] = True
        print("Task marked as complete")
    else:
        print("Error: Task index out of range.")
    
def view_pending_tasks():
    # Criteria: Check for "No working currently" using len()
    if len(tasks) == 0:
        print("No working currently")
        return

    pending = [t for t in tasks if not t["completed"]]
    if not pending:
        print("No pending tasks.")
    else:
        for i, task in enumerate(tasks):
            if not task["completed"]:
                print(f"[{i + 1}] Title: {task['title']} | Due: {task['due_date']}")
                print(f"    Description: {task['description']}")