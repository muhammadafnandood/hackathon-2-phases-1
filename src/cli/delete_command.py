"""
CLI command handler for deleting tasks.
"""

import argparse


def create_delete_parser(subparsers):
    """
    Create the argument parser for the delete command.
    
    Args:
        subparsers: The subparsers object from the main argument parser
    """
    parser_delete = subparsers.add_parser('delete', help='Delete a task')
    parser_delete.add_argument('--id', type=int, required=True, help='ID of the task to delete')
    return parser_delete


def handle_delete_command(controller, args):
    """
    Handle the delete command.
    
    Args:
        controller: The TaskController instance
        args: The parsed command-line arguments
        
    Returns:
        bool: True if the command was handled successfully
    """
    result = controller.delete_task(args.id)
    if result:
        print("Task deleted successfully")
        return True
    else:
        print(f"Error: Task with ID {args.id} not found")
        return False