"""
CLI command handler for toggling task completion.
"""

import argparse


def create_toggle_parser(subparsers):
    """
    Create the argument parser for the toggle command.
    
    Args:
        subparsers: The subparsers object from the main argument parser
    """
    parser_toggle = subparsers.add_parser('toggle', help='Toggle task completion status')
    parser_toggle.add_argument('--id', type=int, required=True, help='ID of the task to toggle')
    return parser_toggle


def handle_toggle_command(controller, args):
    """
    Handle the toggle command.
    
    Args:
        controller: The TaskController instance
        args: The parsed command-line arguments
        
    Returns:
        bool: True if the command was handled successfully
    """
    result = controller.toggle_task_completion(args.id)
    if result:
        task = controller.get_task_by_id(args.id)
        status = "completed" if task.completed else "pending"
        print(f"Task completion status toggled successfully. Now {status}.")
        return True
    else:
        print(f"Error: Task with ID {args.id} not found")
        return False