#!/usr/bin/env python3
"""
Todo CLI Application
A command-line interface for managing todo tasks.
"""

import argparse
import sys

from src.cli.main_cli import main_interactive
from src.controllers.task_controller import TaskController
from src.models.todo_list import TodoList


def main():
    """Main entry point for the Todo CLI application."""
    parser = argparse.ArgumentParser(description='Todo CLI Application')
    parser.add_argument('command', nargs='?', help='Command to execute: add, view, update, delete, toggle, interactive')
    parser.add_argument('--title', help='Title of the task')
    parser.add_argument('--description', help='Description of the task', default='')
    parser.add_argument('--id', type=int, help='ID of the task')
    
    args = parser.parse_args()
    
    # Initialize the task controller with an in-memory todo list
    todo_list = TodoList()
    controller = TaskController(todo_list)
    
    if args.command == 'interactive':
        main_interactive(controller)
    elif args.command == 'add':
        if not args.title:
            print("Error: Title is required for adding a task")
            sys.exit(1)
        result = controller.add_task(args.title, args.description)
        print(f"Task added successfully with ID: {result.id}")
    elif args.command == 'view':
        tasks = controller.view_tasks()
        if not tasks:
            print("No tasks found.")
        else:
            print(f"{'ID':<3} | {'Title':<20} | {'Status':<10}")
            print("-" * 38)
            for task in tasks:
                status = "Completed" if task.completed else "Pending"
                print(f"{task.id:<3} | {task.title[:18]:<20} | {status:<10}")
    elif args.command == 'update':
        if not args.id:
            print("Error: Task ID is required for updating a task")
            sys.exit(1)
        result = controller.update_task(args.id, args.title, args.description)
        if result:
            print("Task updated successfully")
        else:
            print(f"Error: Task with ID {args.id} not found")
    elif args.command == 'delete':
        if not args.id:
            print("Error: Task ID is required for deleting a task")
            sys.exit(1)
        result = controller.delete_task(args.id)
        if result:
            print("Task deleted successfully")
        else:
            print(f"Error: Task with ID {args.id} not found")
    elif args.command == 'toggle':
        if not args.id:
            print("Error: Task ID is required for toggling a task")
            sys.exit(1)
        result = controller.toggle_task_completion(args.id)
        if result:
            task = controller.get_task_by_id(args.id)
            status = "completed" if task.completed else "pending"
            print(f"Task completion status toggled successfully. Now {status}.")
        else:
            print(f"Error: Task with ID {args.id} not found")
    elif not args.command:
        # No command provided, show help
        parser.print_help()
    else:
        print(f"Error: Unknown command '{args.command}'")
        parser.print_help()


if __name__ == "__main__":
    main()