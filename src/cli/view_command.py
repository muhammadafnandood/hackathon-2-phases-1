"""
CLI command handler for viewing tasks.
"""

import argparse


def create_view_parser(subparsers):
    """
    Create the argument parser for the view command.
    
    Args:
        subparsers: The subparsers object from the main argument parser
    """
    parser_view = subparsers.add_parser('view', help='View all tasks')
    return parser_view


def handle_view_command(controller, args):
    """
    Handle the view command.
    
    Args:
        controller: The TaskController instance
        args: The parsed command-line arguments
        
    Returns:
        bool: True if the command was handled successfully
    """
    tasks = controller.view_tasks()
    if not tasks:
        print("No tasks found.")
    else:
        print(f"{'ID':<3} | {'Title':<20} | {'Status':<10}")
        print("-" * 38)
        for task in tasks:
            status = "Completed" if task.completed else "Pending"
            print(f"{task.id:<3} | {task.title[:18]:<20} | {status:<10}")
    return True