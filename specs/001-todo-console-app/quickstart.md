# Quickstart Guide: Evolution of Todo Console Application

## Prerequisites
- Python 3.13+ installed on your system
- Basic command-line familiarity

## Getting Started

### 1. Clone or Download the Project
```bash
# If using a repository
git clone <repository-url>
cd <project-directory>
```

### 2. Run the Application
```bash
python todo.py
# or
python main.py
```

## Using the Application

### Main Menu
Once the application starts, you'll see a menu with numbered options:

```
Evolution of Todo - Main Menu
1. Create Task
2. View Tasks
3. Update Task
4. Delete Task
5. Mark Task Complete
6. Mark Task Incomplete
7. Exit
```

### Creating a Task
1. Select option `1` from the main menu
2. Enter a title for your task (required)
3. Optionally enter a description
4. The application will assign an ID and set the status to "incomplete"

### Viewing Tasks
1. Select option `2` from the main menu
2. All tasks will be displayed with their ID, title, status, and description

### Updating a Task
1. Select option `3` from the main menu
2. Enter the ID of the task you want to update
3. Enter the new title (or press Enter to keep the current title)
4. Enter the new description (or press Enter to keep the current description)

### Deleting a Task
1. Select option `4` from the main menu
2. Enter the ID of the task you want to delete
3. Confirm the deletion if prompted

### Marking a Task Complete/Incomplete
1. Select option `5` (Complete) or `6` (Incomplete) from the main menu
2. Enter the ID of the task you want to update
3. The status will be updated accordingly

### Exiting the Application
1. Select option `7` from the main menu
2. The application will terminate

## Example Workflow

1. Start the application: `python todo.py`
2. Create a task: Select `1`, enter "Buy groceries" as title
3. View tasks: Select `2` to see your task
4. Mark task complete: Select `5`, enter the task ID
5. Exit: Select `7`

## Error Handling
- If you enter an invalid menu option, you'll see an error message and the menu will be displayed again
- If you enter an invalid task ID, you'll receive an error message
- If you try to create a task with an empty title, you'll be prompted to enter a valid title

## Troubleshooting
- If the application doesn't start, ensure you're using Python 3.13+
- If you encounter errors, check that you're entering valid inputs as specified in the prompts