"""
Main CLI router and interactive menu system.
"""

import sys
from ..controllers.task_controller import TaskController


def main_interactive(controller):
    """
    Main interactive menu loop for the CLI application.
    
    Args:
        controller (TaskController): The TaskController instance to use
    """
    print_header()
    
    while True:
        display_menu()
        choice = input("Choose an option: ").strip()
        
        if choice == '1':
            handle_add_task_interactive(controller)
        elif choice == '2':
            handle_view_tasks_interactive(controller)
        elif choice == '3':
            handle_update_task_interactive(controller)
        elif choice == '4':
            handle_delete_task_interactive(controller)
        elif choice == '5':
            handle_toggle_task_interactive(controller)
        elif choice == '6':
            handle_exit_interactive()
            break
        else:
            print("\nError: Invalid menu choice. Please enter a number between 1-6.\n")


def print_header():
    """Print the application header."""
    print("\n" + "="*40)
    print("Spec-Driven Todo CLI")
    print("Manage your tasks efficiently")
    print("="*40 + "\n")


def display_menu():
    """Display the main menu options."""
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Toggle Task Completion")
    print("6. Exit Application")
    print()


def handle_add_task_interactive(controller):
    """Handle adding a task in interactive mode."""
    print("\n--- Add Task ---")
    title = input("Enter task title: ").strip()
    
    if not title:
        print("Error: Title cannot be empty.\n")
        return
    
    description = input("Enter task description (optional): ").strip()
    
    try:
        result = controller.add_task(title, description)
        print(f"Task added successfully with ID: {result.id}\n")
    except Exception as e:
        print(f"Error: {str(e)}\n")


def handle_view_tasks_interactive(controller):
    """Handle viewing tasks in interactive mode."""
    print("\n--- View Tasks ---")
    tasks = controller.view_tasks()
    
    if not tasks:
        print("No tasks found.\n")
    else:
        print(f"{'ID':<3} | {'Title':<20} | {'Status':<10}")
        print("-" * 38)
        for task in tasks:
            status = "Completed" if task.completed else "Pending"
            print(f"{task.id:<3} | {task.title[:18]:<20} | {status:<10}")
        print()


def handle_update_task_interactive(controller):
    """Handle updating a task in interactive mode."""
    print("\n--- Update Task ---")
    try:
        task_id = int(input("Enter task ID to update: "))
    except ValueError:
        print("Error: Invalid task ID. Please enter a number.\n")
        return
    
    # Check if task exists
    task = controller.get_task_by_id(task_id)
    if not task:
        print(f"Error: Task with ID {task_id} not found\n")
        return
    
    print(f"Current title: {task.title}")
    new_title = input("Enter new title (leave blank to keep current): ").strip()
    
    print(f"Current description: {task.description}")
    new_description = input("Enter new description (leave blank to keep current): ").strip()
    
    # Prepare parameters - use None to keep existing values if input is blank
    title_param = new_title if new_title else None
    description_param = new_description if new_description else None
    
    result = controller.update_task(task_id, title_param, description_param)
    if result:
        print("Task updated successfully\n")
    else:
        print(f"Error: Task with ID {task_id} could not be updated\n")


def handle_delete_task_interactive(controller):
    """Handle deleting a task in interactive mode."""
    print("\n--- Delete Task ---")
    try:
        task_id = int(input("Enter task ID to delete: "))
    except ValueError:
        print("Error: Invalid task ID. Please enter a number.\n")
        return
    
    result = controller.delete_task(task_id)
    if result:
        print("Task deleted successfully\n")
    else:
        print(f"Error: Task with ID {task_id} not found\n")


def handle_toggle_task_interactive(controller):
    """Handle toggling task completion in interactive mode."""
    print("\n--- Toggle Task Completion ---")
    try:
        task_id = int(input("Enter task ID to toggle: "))
    except ValueError:
        print("Error: Invalid task ID. Please enter a number.\n")
        return
    
    result = controller.toggle_task_completion(task_id)
    if result:
        task = controller.get_task_by_id(task_id)
        status = "completed" if task.completed else "pending"
        print(f"Task completion status toggled successfully. Now {status}.\n")
    else:
        print(f"Error: Task with ID {task_id} not found\n")


def handle_exit_interactive():
    """Handle exiting the application in interactive mode."""
    print("\nThank you for using the Todo CLI application!")
    print("Goodbye!\n")