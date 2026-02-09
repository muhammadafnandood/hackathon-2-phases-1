"""
CLI command handler for updating tasks.
"""

import argparse


def create_update_parser(subparsers):
    """
    Create the argument parser for the update command.
    
    Args:
        subparsers: The subparsers object from the main argument parser
    """
    parser_update = subparsers.add_parser('update', help='Update a task')
    parser_update.add_argument('--id', type=int, required=True, help='ID of the task to update')
    parser_update.add_argument('--title', help='New title for the task (optional)', default=None)
    parser_update.add_argument('--description', help='New description for the task (optional)', default=None)
    return parser_update


def handle_update_command(controller, args):
    """
    Handle the update command.
    
    Args:
        controller: The TaskController instance
        args: The parsed command-line arguments
        
    Returns:
        bool: True if the command was handled successfully
    """
    # Prepare the title and description parameters
    # If the user didn't provide these arguments, pass None to keep existing values
    title = args.title if hasattr(args, 'title') and args.title is not None else None
    description = args.description if hasattr(args, 'description') and args.description is not None else None
    
    result = controller.update_task(args.id, title, description)
    if result:
        print("Task updated successfully")
        return True
    else:
        print(f"Error: Task with ID {args.id} not found")
        return False