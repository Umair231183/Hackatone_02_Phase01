#!/usr/bin/env python3
"""
Evolution of Todo - Phase I
A colorful and attractive console-based task management application.

This application allows users to:
1. Create new tasks
2. View all tasks
3. Update existing tasks
4. Delete tasks
5. Mark tasks as complete/incomplete
6. Filter tasks by status
7. Search tasks by title
8. View task statistics

All data is stored in-memory only and will be lost when the application exits.
"""

import sys
from typing import List, Optional
from datetime import datetime
import os
import time


# ANSI color codes
class Colors:
    RESET = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'
    REVERSE = '\033[7m'
    
    # Text colors
    BLACK = '\033[30m'
    RED = '\033[31m'
    GREEN = '\033[32m'
    YELLOW = '\033[33m'
    BLUE = '\033[34m'
    MAGENTA = '\033[35m'
    CYAN = '\033[36m'
    WHITE = '\033[37m'
    
    # Bright text colors
    BRIGHT_BLACK = '\033[90m'
    BRIGHT_RED = '\033[91m'
    BRIGHT_GREEN = '\033[92m'
    BRIGHT_YELLOW = '\033[93m'
    BRIGHT_BLUE = '\033[94m'
    BRIGHT_MAGENTA = '\033[95m'
    BRIGHT_CYAN = '\033[96m'
    BRIGHT_WHITE = '\033[97m'
    
    # Background colors
    BG_BLACK = '\033[40m'
    BG_RED = '\033[41m'
    BG_GREEN = '\033[42m'
    BG_YELLOW = '\033[43m'
    BG_BLUE = '\033[44m'
    BG_MAGENTA = '\033[45m'
    BG_CYAN = '\033[46m'
    BG_WHITE = '\033[47m'
    
    # Bright background colors
    BG_BRIGHT_BLACK = '\033[100m'
    BG_BRIGHT_RED = '\033[101m'
    BG_BRIGHT_GREEN = '\033[102m'
    BG_BRIGHT_YELLOW = '\033[103m'
    BG_BRIGHT_BLUE = '\033[104m'
    BG_BRIGHT_MAGENTA = '\033[105m'
    BG_BRIGHT_CYAN = '\033[106m'
    BG_BRIGHT_WHITE = '\033[107m'


def colored(text, color):
    """Return colored text"""
    return f"{color}{text}{Colors.RESET}"


def print_colored(text, color, end='\n'):
    """Print colored text"""
    print(f"{color}{text}{Colors.RESET}", end=end)


def clear_screen():
    """Clear the terminal screen"""
    os.system('cls' if os.name == 'nt' else 'clear')


def animate_text(text, color=Colors.BRIGHT_WHITE, delay=0.02):
    """Animate text with a typing effect"""
    for char in text:
        print(f"{color}{char}{Colors.RESET}", end='', flush=True)
        time.sleep(delay)
    print()  # New line after animation


def draw_header():
    """Draw a colorful header for the application with logo"""
    clear_screen()
    print_colored("╔" + "═" * 60 + "╗", Colors.BRIGHT_CYAN)
    print_colored("║" + " ".center(60) + "║", Colors.BRIGHT_CYAN)
    
    # Logo: Evolution of Todo
    print_colored("║" + "███████╗ █████╗ ███████╗████████╗ ██████╗ ██████╗ ██╗  ██╗".center(60) + "║", Colors.BRIGHT_MAGENTA)
    print_colored("║" + "██╔════╝██╔══██╗██╔════╝╚══██╔══╝██╔═══██╗██╔══██╗██║ ██╔╝".center(60) + "║", Colors.BRIGHT_MAGENTA)
    print_colored("║" + "█████╗  ███████║███████╗   ██║   ██║   ██║██████╔╝█████╔╝ ".center(60) + "║", Colors.BRIGHT_MAGENTA)
    print_colored("║" + "██╔══╝  ██╔══██║╚════██║   ██║   ██║   ██║██╔══██╗██╔═██╗ ".center(60) + "║", Colors.BRIGHT_MAGENTA)
    print_colored("║" + "██║     ██║  ██║███████║   ██║   ╚██████╔╝██║  ██║██║  ██╗".center(60) + "║", Colors.BRIGHT_MAGENTA)
    print_colored("║" + "╚═╝     ╚═╝  ╚═╝╚══════╝   ╚═╝    ╚═════╝ ╚═╝  ╚═╝╚═╝  ╚═╝".center(60) + "║", Colors.BRIGHT_MAGENTA)
    
    print_colored("║" + " ".center(60) + "║", Colors.BRIGHT_CYAN)
    print_colored("║" + "EVOLUTION OF TODO - PHASE I".center(60) + "║", Colors.BRIGHT_MAGENTA)
    print_colored("║" + " ".center(60) + "║", Colors.BRIGHT_CYAN)
    print_colored("║" + "A Colorful & Feature-Rich Task Manager".center(60) + "║", Colors.BRIGHT_YELLOW)
    print_colored("║" + " ".center(60) + "║", Colors.BRIGHT_CYAN)
    print_colored("╚" + "═" * 60 + "╝", Colors.BRIGHT_CYAN)
    print()


def draw_footer():
    """Draw a colorful footer for the application"""
    print()
    print_colored("╔" + "═" * 60 + "╗", Colors.BRIGHT_CYAN)
    print_colored("║" + " ".center(60) + "║", Colors.BRIGHT_CYAN)
    print_colored("║" + "Powered by Evolution of Todo - Phase I".center(60) + "║", Colors.BRIGHT_MAGENTA)
    print_colored("║" + " ".center(60) + "║", Colors.BRIGHT_CYAN)
    print_colored("╚" + "═" * 60 + "╝", Colors.BRIGHT_CYAN)


class Task:
    """Represents a single task with ID, Title, Description, Status, and Creation Date attributes"""
    
    def __init__(self, task_id: int, title: str, description: str = "", status: str = "incomplete", created_at: datetime = None):
        """
        Initialize a Task instance.
        
        Args:
            task_id (int): Unique identifier for the task (auto-generated)
            title (str): The main description of the task (required, non-empty)
            description (str): Additional details about the task (optional)
            status (str): Current status of the task ("complete" or "incomplete", default "incomplete")
            created_at (datetime): Timestamp when the task was created
        """
        if not title or len(title.strip()) == 0:
            raise ValueError("Title must not be empty")
        
        if status not in ["complete", "incomplete"]:
            raise ValueError("Status must be either 'complete' or 'incomplete'")
        
        self.id = task_id
        self.title = title.strip()
        self.description = description.strip()
        self.status = status
        self.created_at = created_at or datetime.now()
    
    def __str__(self):
        """String representation of the task"""
        status_icon = "✓" if self.status == "complete" else "○"
        return f"{status_icon} [{self.id}] {self.title} - {self.status} (Created: {self.created_at.strftime('%Y-%m-%d %H:%M')})"
    
    def __repr__(self):
        """String representation for debugging"""
        return f"Task(id={self.id}, title='{self.title}', status='{self.status}', created_at={self.created_at})"


class TodoApp:
    """Main application class managing tasks in memory"""
    
    def __init__(self):
        """Initialize the application with an empty task list and auto-incrementing ID"""
        self.tasks: List[Task] = []
        self.next_id = 1
    
    def get_next_id(self) -> int:
        """Generate and return the next available task ID"""
        current_id = self.next_id
        self.next_id += 1
        return current_id
    
    def add_task(self, title: str, description: str = "") -> Task:
        """
        Add a new task to the list.
        
        Args:
            title (str): The title of the task (required)
            description (str): The description of the task (optional)
            
        Returns:
            Task: The newly created task
        """
        if not title or len(title.strip()) == 0:
            raise ValueError("Title must not be empty")
        
        task_id = self.get_next_id()
        task = Task(task_id, title, description)
        self.tasks.append(task)
        return task
    
    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """
        Find a task by its ID.
        
        Args:
            task_id (int): The ID of the task to find
            
        Returns:
            Task or None: The task if found, None otherwise
        """
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None
    
    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> bool:
        """
        Update an existing task's title or description.
        
        Args:
            task_id (int): The ID of the task to update
            title (str, optional): New title for the task
            description (str, optional): New description for the task
            
        Returns:
            bool: True if the task was updated, False if not found
        """
        task = self.get_task_by_id(task_id)
        if not task:
            return False
        
        if title is not None:
            if not title or len(title.strip()) == 0:
                raise ValueError("Title must not be empty")
            task.title = title.strip()
        
        if description is not None:
            task.description = description.strip()
        
        return True
    
    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by its ID.
        
        Args:
            task_id (int): The ID of the task to delete
            
        Returns:
            bool: True if the task was deleted, False if not found
        """
        task = self.get_task_by_id(task_id)
        if not task:
            return False
        
        self.tasks.remove(task)
        return True
    
    def mark_task_complete(self, task_id: int) -> bool:
        """
        Mark a task as complete.
        
        Args:
            task_id (int): The ID of the task to mark complete
            
        Returns:
            bool: True if the task was marked complete, False if not found
        """
        task = self.get_task_by_id(task_id)
        if not task:
            return False
        
        task.status = "complete"
        return True
    
    def mark_task_incomplete(self, task_id: int) -> bool:
        """
        Mark a task as incomplete.
        
        Args:
            task_id (int): The ID of the task to mark incomplete
            
        Returns:
            bool: True if the task was marked incomplete, False if not found
        """
        task = self.get_task_by_id(task_id)
        if not task:
            return False
        
        task.status = "incomplete"
        return True
    
    def get_all_tasks(self) -> List[Task]:
        """
        Get all tasks in the list.
        
        Returns:
            List[Task]: List of all tasks
        """
        return self.tasks
    
    def get_tasks_by_status(self, status: str) -> List[Task]:
        """
        Get tasks filtered by status.
        
        Args:
            status (str): The status to filter by ("complete" or "incomplete")
            
        Returns:
            List[Task]: List of tasks with the specified status
        """
        return [task for task in self.tasks if task.status == status]
    
    def search_tasks(self, query: str) -> List[Task]:
        """
        Search tasks by title or description.
        
        Args:
            query (str): The search query
            
        Returns:
            List[Task]: List of tasks matching the query
        """
        query = query.lower()
        return [task for task in self.tasks if query in task.title.lower() or query in task.description.lower()]
    
    def get_task_statistics(self) -> dict:
        """
        Get statistics about tasks.
        
        Returns:
            dict: Dictionary with task statistics
        """
        total = len(self.tasks)
        completed = len([task for task in self.tasks if task.status == "complete"])
        incomplete = total - completed
        
        return {
            "total": total,
            "completed": completed,
            "incomplete": incomplete,
            "completion_rate": (completed / total * 100) if total > 0 else 0
        }
    
    def display_tasks(self, tasks: List[Task] = None):
        """
        Display tasks in a formatted way.
        
        Args:
            tasks (List[Task], optional): List of tasks to display. If None, displays all tasks.
        """
        if tasks is None:
            tasks = self.tasks
        
        if not tasks:
            print_colored("No tasks available.", Colors.BRIGHT_YELLOW)
            return
        
        print_colored("\n" + "╔" + "═" * 60 + "╗", Colors.BRIGHT_CYAN)
        print_colored("║" + "TASK LIST".center(60) + "║", Colors.BRIGHT_MAGENTA)
        print_colored("╠" + "═" * 60 + "╣", Colors.BRIGHT_CYAN)
        
        for i, task in enumerate(tasks):
            status_icon = "✅" if task.status == "complete" else "⏳"
            status_color = Colors.BRIGHT_GREEN if task.status == "complete" else Colors.BRIGHT_YELLOW
            print_colored(f"║ {status_icon} [{task.id:2d}] {task.title:<45} ║", status_color)
            if task.description:
                print_colored(f"║      Description: {task.description:<40} ║", Colors.BRIGHT_WHITE)
            print_colored(f"║      Created: {task.created_at.strftime('%Y-%m-%d %H:%M'):<43} ║", Colors.BRIGHT_BLUE)
            print_colored("╠" + "─" * 60 + "╣", Colors.BRIGHT_CYAN)
        
        print_colored("╚" + "═" * 60 + "╝", Colors.BRIGHT_CYAN)
    
    def display_statistics(self):
        """Display task statistics"""
        stats = self.get_task_statistics()
        
        print_colored("\n" + "╔" + "═" * 40 + "╗", Colors.BRIGHT_CYAN)
        print_colored("║" + "TASK STATISTICS".center(40) + "║", Colors.BRIGHT_MAGENTA)
        print_colored("╠" + "═" * 40 + "╣", Colors.BRIGHT_CYAN)
        print_colored(f"║ Total Tasks:     {stats['total']:>18} ║", Colors.BRIGHT_WHITE)
        print_colored(f"║ Completed:       {stats['completed']:>18} ║", Colors.BRIGHT_GREEN)
        print_colored(f"║ Incomplete:      {stats['incomplete']:>18} ║", Colors.BRIGHT_YELLOW)
        print_colored(f"║ Completion Rate: {stats['completion_rate']:>16.1f}% ║", Colors.BRIGHT_CYAN)
        print_colored("╚" + "═" * 40 + "╝", Colors.BRIGHT_CYAN)


def get_user_input(prompt: str) -> str:
    """
    Get input from the user with proper error handling.
    
    Args:
        prompt (str): The prompt to display to the user
        
    Returns:
        str: The user's input
    """
    try:
        return input(prompt).strip()
    except (EOFError, KeyboardInterrupt):
        print_colored("\n\nApplication interrupted. Exiting...", Colors.BRIGHT_RED)
        sys.exit(0)


def display_menu():
    """Display the main menu options with styling and colors"""
    draw_header()
    
    print_colored("┌" + "─" * 50 + "┐", Colors.BRIGHT_MAGENTA)
    print_colored("│" + "SELECT AN OPTION".center(50) + "│", Colors.BRIGHT_WHITE)
    print_colored("├" + "─" * 50 + "┤", Colors.BRIGHT_MAGENTA)
    print_colored("│  1. 📝 Create New Task                         │", Colors.BRIGHT_WHITE)
    print_colored("│  2. 📋 View All Tasks                          │", Colors.BRIGHT_WHITE)
    print_colored("│  3. 🔍 Search Tasks                            │", Colors.BRIGHT_WHITE)
    print_colored("│  4. ✅ View Completed Tasks                    │", Colors.BRIGHT_WHITE)
    print_colored("│  5. ⏳ View Incomplete Tasks                   │", Colors.BRIGHT_WHITE)
    print_colored("│  6. 📊 View Task Statistics                    │", Colors.BRIGHT_WHITE)
    print_colored("│  7. ✏️  Update Task                            │", Colors.BRIGHT_WHITE)
    print_colored("│  8. 🗑️  Delete Task                            │", Colors.BRIGHT_WHITE)
    print_colored("│  9. ✅ Mark Task Complete                      │", Colors.BRIGHT_WHITE)
    print_colored("│ 10. ⏳ Mark Task Incomplete                     │", Colors.BRIGHT_WHITE)
    print_colored("│ 11. 🚪 Exit Application                        │", Colors.BRIGHT_WHITE)
    print_colored("└" + "─" * 50 + "┘", Colors.BRIGHT_MAGENTA)


def handle_create_task(app: TodoApp):
    """Handle the create task menu option"""
    print_colored("\n" + "┌" + "─" * 40 + "┐", Colors.BRIGHT_CYAN)
    print_colored("│" + "📝 CREATE NEW TASK".center(40) + "│", Colors.BRIGHT_MAGENTA)
    print_colored("└" + "─" * 40 + "┘", Colors.BRIGHT_CYAN)
    
    title = get_user_input(colored("Enter task title (required): ", Colors.BRIGHT_WHITE))
    
    if not title:
        print_colored("❌ Error: Title cannot be empty.", Colors.BRIGHT_RED)
        input(colored("\nPress Enter to continue...", Colors.BRIGHT_YELLOW))
        return
    
    description = get_user_input(colored("Enter task description (optional, press Enter to skip): ", Colors.BRIGHT_WHITE))
    
    try:
        task = app.add_task(title, description)
        print_colored(f"✅ Task created successfully with ID: {task.id}", Colors.BRIGHT_GREEN)
    except ValueError as e:
        print_colored(f"❌ Error: {e}", Colors.BRIGHT_RED)
    
    input(colored("\nPress Enter to continue...", Colors.BRIGHT_YELLOW))


def handle_view_tasks(app: TodoApp):
    """Handle the view all tasks menu option"""
    print_colored("\n" + "┌" + "─" * 40 + "┐", Colors.BRIGHT_CYAN)
    print_colored("│" + "📋 VIEW ALL TASKS".center(40) + "│", Colors.BRIGHT_MAGENTA)
    print_colored("└" + "─" * 40 + "┘", Colors.BRIGHT_CYAN)
    
    if not app.get_all_tasks():
        print_colored("No tasks available.", Colors.BRIGHT_YELLOW)
    else:
        app.display_tasks()
    
    input(colored("\nPress Enter to continue...", Colors.BRIGHT_YELLOW))


def handle_search_tasks(app: TodoApp):
    """Handle the search tasks menu option"""
    print_colored("\n" + "┌" + "─" * 40 + "┐", Colors.BRIGHT_CYAN)
    print_colored("│" + "🔍 SEARCH TASKS".center(40) + "│", Colors.BRIGHT_MAGENTA)
    print_colored("└" + "─" * 40 + "┘", Colors.BRIGHT_CYAN)
    
    query = get_user_input(colored("Enter search query: ", Colors.BRIGHT_WHITE))
    
    if not query:
        print_colored("❌ Error: Search query cannot be empty.", Colors.BRIGHT_RED)
        input(colored("\nPress Enter to continue...", Colors.BRIGHT_YELLOW))
        return
    
    results = app.search_tasks(query)
    
    if not results:
        print_colored(f"No tasks found matching '{query}'.", Colors.BRIGHT_YELLOW)
    else:
        print_colored(f"\nFound {len(results)} task(s) matching '{query}':", Colors.BRIGHT_GREEN)
        app.display_tasks(results)
    
    input(colored("\nPress Enter to continue...", Colors.BRIGHT_YELLOW))


def handle_view_completed_tasks(app: TodoApp):
    """Handle the view completed tasks menu option"""
    print_colored("\n" + "┌" + "─" * 40 + "┐", Colors.BRIGHT_CYAN)
    print_colored("│" + "✅ VIEW COMPLETED TASKS".center(40) + "│", Colors.BRIGHT_MAGENTA)
    print_colored("└" + "─" * 40 + "┘", Colors.BRIGHT_CYAN)
    
    completed_tasks = app.get_tasks_by_status("complete")
    
    if not completed_tasks:
        print_colored("No completed tasks available.", Colors.BRIGHT_YELLOW)
    else:
        app.display_tasks(completed_tasks)
    
    input(colored("\nPress Enter to continue...", Colors.BRIGHT_YELLOW))


def handle_view_incomplete_tasks(app: TodoApp):
    """Handle the view incomplete tasks menu option"""
    print_colored("\n" + "┌" + "─" * 40 + "┐", Colors.BRIGHT_CYAN)
    print_colored("│" + "⏳ VIEW INCOMPLETE TASKS".center(40) + "│", Colors.BRIGHT_MAGENTA)
    print_colored("└" + "─" * 40 + "┘", Colors.BRIGHT_CYAN)
    
    incomplete_tasks = app.get_tasks_by_status("incomplete")
    
    if not incomplete_tasks:
        print_colored("No incomplete tasks available.", Colors.BRIGHT_YELLOW)
    else:
        app.display_tasks(incomplete_tasks)
    
    input(colored("\nPress Enter to continue...", Colors.BRIGHT_YELLOW))


def handle_view_statistics(app: TodoApp):
    """Handle the view statistics menu option"""
    print_colored("\n" + "┌" + "─" * 40 + "┐", Colors.BRIGHT_CYAN)
    print_colored("│" + "📊 TASK STATISTICS".center(40) + "│", Colors.BRIGHT_MAGENTA)
    print_colored("└" + "─" * 40 + "┘", Colors.BRIGHT_CYAN)
    
    app.display_statistics()
    
    input(colored("\nPress Enter to continue...", Colors.BRIGHT_YELLOW))


def handle_update_task(app: TodoApp):
    """Handle the update task menu option"""
    print_colored("\n" + "┌" + "─" * 40 + "┐", Colors.BRIGHT_CYAN)
    print_colored("│" + "✏️  UPDATE TASK".center(40) + "│", Colors.BRIGHT_MAGENTA)
    print_colored("└" + "─" * 40 + "┘", Colors.BRIGHT_CYAN)
    
    try:
        task_id_input = get_user_input(colored("Enter task ID to update: ", Colors.BRIGHT_WHITE))
        if not task_id_input:
            print_colored("❌ Error: Task ID cannot be empty.", Colors.BRIGHT_RED)
            input(colored("\nPress Enter to continue...", Colors.BRIGHT_YELLOW))
            return
        
        task_id = int(task_id_input)
    except ValueError:
        print_colored("❌ Error: Invalid task ID. Please enter a number.", Colors.BRIGHT_RED)
        input(colored("\nPress Enter to continue...", Colors.BRIGHT_YELLOW))
        return
    
    task = app.get_task_by_id(task_id)
    if not task:
        print_colored(f"❌ Error: Task with ID {task_id} not found.", Colors.BRIGHT_RED)
        input(colored("\nPress Enter to continue...", Colors.BRIGHT_YELLOW))
        return
    
    print_colored(f"\nCurrent task: {task}", Colors.BRIGHT_WHITE)
    
    new_title = get_user_input(colored(f"Enter new title (current: '{task.title}', press Enter to keep current): ", Colors.BRIGHT_WHITE))
    new_description = get_user_input(colored(f"Enter new description (current: '{task.description}', press Enter to keep current): ", Colors.BRIGHT_WHITE))
    
    # Use None if user didn't provide new value, to keep the original
    title_to_update = new_title if new_title else None
    description_to_update = new_description if new_description else None
    
    try:
        if app.update_task(task_id, title_to_update, description_to_update):
            print_colored("✅ Task updated successfully.", Colors.BRIGHT_GREEN)
        else:
            print_colored(f"❌ Error: Failed to update task with ID {task_id}.", Colors.BRIGHT_RED)
    except ValueError as e:
        print_colored(f"❌ Error: {e}", Colors.BRIGHT_RED)
    
    input(colored("\nPress Enter to continue...", Colors.BRIGHT_YELLOW))


def handle_delete_task(app: TodoApp):
    """Handle the delete task menu option"""
    print_colored("\n" + "┌" + "─" * 40 + "┐", Colors.BRIGHT_CYAN)
    print_colored("│" + "🗑️  DELETE TASK".center(40) + "│", Colors.BRIGHT_MAGENTA)
    print_colored("└" + "─" * 40 + "┘", Colors.BRIGHT_CYAN)
    
    try:
        task_id_input = get_user_input(colored("Enter task ID to delete: ", Colors.BRIGHT_WHITE))
        if not task_id_input:
            print_colored("❌ Error: Task ID cannot be empty.", Colors.BRIGHT_RED)
            input(colored("\nPress Enter to continue...", Colors.BRIGHT_YELLOW))
            return
        
        task_id = int(task_id_input)
    except ValueError:
        print_colored("❌ Error: Invalid task ID. Please enter a number.", Colors.BRIGHT_RED)
        input(colored("\nPress Enter to continue...", Colors.BRIGHT_YELLOW))
        return
    
    task = app.get_task_by_id(task_id)
    if not task:
        print_colored(f"❌ Error: Task with ID {task_id} not found.", Colors.BRIGHT_RED)
        input(colored("\nPress Enter to continue...", Colors.BRIGHT_YELLOW))
        return
    
    print_colored(f"\nAbout to delete: {task}", Colors.BRIGHT_WHITE)
    confirm = get_user_input(colored("Confirm deletion (y/N): ", Colors.BRIGHT_YELLOW)).lower()
    
    if confirm in ['y', 'yes']:
        if app.delete_task(task_id):
            print_colored("✅ Task deleted successfully.", Colors.BRIGHT_GREEN)
        else:
            print_colored(f"❌ Error: Failed to delete task with ID {task_id}.", Colors.BRIGHT_RED)
    else:
        print_colored("❌ Deletion cancelled.", Colors.BRIGHT_YELLOW)
    
    input(colored("\nPress Enter to continue...", Colors.BRIGHT_YELLOW))


def handle_mark_complete(app: TodoApp):
    """Handle the mark task complete menu option"""
    print_colored("\n" + "┌" + "─" * 40 + "┐", Colors.BRIGHT_CYAN)
    print_colored("│" + "✅ MARK TASK COMPLETE".center(40) + "│", Colors.BRIGHT_MAGENTA)
    print_colored("└" + "─" * 40 + "┘", Colors.BRIGHT_CYAN)
    
    try:
        task_id_input = get_user_input(colored("Enter task ID to mark complete: ", Colors.BRIGHT_WHITE))
        if not task_id_input:
            print_colored("❌ Error: Task ID cannot be empty.", Colors.BRIGHT_RED)
            input(colored("\nPress Enter to continue...", Colors.BRIGHT_YELLOW))
            return
        
        task_id = int(task_id_input)
    except ValueError:
        print_colored("❌ Error: Invalid task ID. Please enter a number.", Colors.BRIGHT_RED)
        input(colored("\nPress Enter to continue...", Colors.BRIGHT_YELLOW))
        return
    
    task = app.get_task_by_id(task_id)
    if not task:
        print_colored(f"❌ Error: Task with ID {task_id} not found.", Colors.BRIGHT_RED)
        input(colored("\nPress Enter to continue...", Colors.BRIGHT_YELLOW))
        return
    
    if app.mark_task_complete(task_id):
        print_colored(f"✅ Task {task_id} marked as complete.", Colors.BRIGHT_GREEN)
    else:
        print_colored(f"❌ Error: Failed to mark task {task_id} as complete.", Colors.BRIGHT_RED)
    
    input(colored("\nPress Enter to continue...", Colors.BRIGHT_YELLOW))


def handle_mark_incomplete(app: TodoApp):
    """Handle the mark task incomplete menu option"""
    print_colored("\n" + "┌" + "─" * 40 + "┐", Colors.BRIGHT_CYAN)
    print_colored("│" + "⏳ MARK TASK INCOMPLETE".center(40) + "│", Colors.BRIGHT_MAGENTA)
    print_colored("└" + "─" * 40 + "┘", Colors.BRIGHT_CYAN)
    
    try:
        task_id_input = get_user_input(colored("Enter task ID to mark incomplete: ", Colors.BRIGHT_WHITE))
        if not task_id_input:
            print_colored("❌ Error: Task ID cannot be empty.", Colors.BRIGHT_RED)
            input(colored("\nPress Enter to continue...", Colors.BRIGHT_YELLOW))
            return
        
        task_id = int(task_id_input)
    except ValueError:
        print_colored("❌ Error: Invalid task ID. Please enter a number.", Colors.BRIGHT_RED)
        input(colored("\nPress Enter to continue...", Colors.BRIGHT_YELLOW))
        return
    
    task = app.get_task_by_id(task_id)
    if not task:
        print_colored(f"❌ Error: Task with ID {task_id} not found.", Colors.BRIGHT_RED)
        input(colored("\nPress Enter to continue...", Colors.BRIGHT_YELLOW))
        return
    
    if app.mark_task_incomplete(task_id):
        print_colored(f"✅ Task {task_id} marked as incomplete.", Colors.BRIGHT_GREEN)
    else:
        print_colored(f"❌ Error: Failed to mark task {task_id} as incomplete.", Colors.BRIGHT_RED)
    
    input(colored("\nPress Enter to continue...", Colors.BRIGHT_YELLOW))


def main():
    """Main application entry point"""
    # Welcome animation
    clear_screen()
    animate_text("🎉 Welcome to Evolution of Todo - Phase I! 🎉", Colors.BRIGHT_GREEN, 0.05)
    animate_text("A colorful and feature-rich task management application.", Colors.BRIGHT_CYAN, 0.03)
    print()
    input(colored("Press Enter to continue...", Colors.BRIGHT_YELLOW))
    
    # Initialize the application
    app = TodoApp()
    
    # Main application loop
    while True:
        display_menu()
        
        choice = get_user_input(colored("\nSelect an option (1-11): ", Colors.BRIGHT_CYAN))
        
        if choice == '1':
            handle_create_task(app)
        elif choice == '2':
            handle_view_tasks(app)
        elif choice == '3':
            handle_search_tasks(app)
        elif choice == '4':
            handle_view_completed_tasks(app)
        elif choice == '5':
            handle_view_incomplete_tasks(app)
        elif choice == '6':
            handle_view_statistics(app)
        elif choice == '7':
            handle_update_task(app)
        elif choice == '8':
            handle_delete_task(app)
        elif choice == '9':
            handle_mark_complete(app)
        elif choice == '10':
            handle_mark_incomplete(app)
        elif choice == '11':
            print_colored("\n👋 Thank you for using Evolution of Todo. Goodbye!", Colors.BRIGHT_GREEN)
            draw_footer()
            break
        else:
            print_colored(f"\n❌ Invalid option: {choice}. Please select a number between 1 and 11.", Colors.BRIGHT_RED)
            input(colored("\nPress Enter to continue...", Colors.BRIGHT_YELLOW))


if __name__ == "__main__":
    main()